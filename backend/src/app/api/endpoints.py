from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os
import shutil
from ..database import get_db, models
from ..core.security import create_access_token, verify_password, get_password_hash
from ..core.validators import validate_file_extension, get_safe_filename
from ..config.settings import get_settings
from ..invoice_processor.extractor import PDFExtractor
from datetime import datetime
from . import schemas

router = APIRouter()
settings = get_settings()

# Placeholder for user management (would normally be in DB)
FAKE_USERS_DB = {
    "admin": {
        "username": "admin",
        "hashed_password": get_password_hash("admin123"),
    }
}

@router.post("/auth/login", response_model=schemas.Token)
async def login(user_data: schemas.UserLogin):
    user = FAKE_USERS_DB.get(user_data.username)
    if not user or not verify_password(user_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    access_token = create_access_token(data={"sub": user["username"]})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/invoices/upload", response_model=schemas.InvoiceResponse)
async def upload_invoice(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not validate_file_extension(file.filename):
        raise HTTPException(status_code=400, detail="File type not allowed")
    
    safe_name = get_safe_filename(file.filename)
    upload_path = os.path.join(settings.UPLOAD_DIR, "pending", safe_name)
    
    with open(upload_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process
    try:
        extractor = PDFExtractor(upload_path)
        extracted_data = extractor.extract()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error extracting data: {str(e)}")
    
    # Check for duplicates (Upsert logic)
    existing_invoice = None
    if extracted_data.get("invoice_number"):
        existing_invoice = db.query(models.Invoice).filter(
            models.Invoice.invoice_number == extracted_data["invoice_number"]
        ).first()

    if existing_invoice:
        # Update existing
        for key, value in extracted_data.items():
            if value is not None:
                setattr(existing_invoice, key, value)
        existing_invoice.date_updated = datetime.utcnow()
        existing_invoice.status = "PROCESSED"
        db_invoice = existing_invoice
    else:
        # Create new
        db_invoice = models.Invoice(
            **extracted_data,
            file_path=upload_path,
            file_type=safe_name.split(".")[-1],
            status="PROCESSED" if extracted_data.get("total_amount") else "PENDING"
        )
        db.add(db_invoice)
    
    try:
        db.commit()
        db.refresh(db_invoice)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    
    return db_invoice

@router.get("/invoices", response_model=List[schemas.InvoiceResponse])
async def list_invoices(db: Session = Depends(get_db)):
    return db.query(models.Invoice).all()

@router.get("/metrics", response_model=schemas.DashboardMetrics)
async def get_metrics(db: Session = Depends(get_db)):
    invoices = db.query(models.Invoice).all()
    
    total = sum(i.total_amount for i in invoices)
    pending = len([i for i in invoices if i.status == "PENDING"])
    processed = len([i for i in invoices if i.status == "PROCESSED"])
    
    # Group by provider/issuer
    providers_breakdown = {}
    for inv in invoices:
        issuer = inv.issuer_name or "Desconocido"
        if issuer not in providers_breakdown:
            providers_breakdown[issuer] = {
                "total": 0.0,
                "count": 0,
                "invoices": []
            }
        providers_breakdown[issuer]["total"] += inv.total_amount
        providers_breakdown[issuer]["count"] += 1
        providers_breakdown[issuer]["invoices"].append({
            "id": inv.id,
            "invoice_number": inv.invoice_number,
            "total": inv.total_amount,
            "date_due": inv.date_due.isoformat() if inv.date_due else None
        })
    
    # Top clients/providers
    top_providers = sorted(
        [{"name": k, "total": v["total"], "count": v["count"]} 
         for k, v in providers_breakdown.items()],
        key=lambda x: x["total"],
        reverse=True
    )[:5]
    
    # Monthly evolution (simplified - group by month)
    from collections import defaultdict
    monthly_data = defaultdict(float)
    for inv in invoices:
        if inv.date_issued:
            month_key = inv.date_issued.strftime("%Y-%m")
            monthly_data[month_key] += inv.total_amount
    
    monthly_evolution = [
        {"name": k, "amount": v} 
        for k, v in sorted(monthly_data.items())
    ]
    
    return {
        "total_invoiced": total,
        "pending_count": pending,
        "processed_count": processed,
        "top_clients": top_providers,
        "monthly_evolution": monthly_evolution,
        "providers_breakdown": providers_breakdown
    }
