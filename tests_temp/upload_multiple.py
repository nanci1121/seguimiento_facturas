"""
Upload multiple invoices to demonstrate multi-provider dashboard.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database import SessionLocal, models
import os

folder = "d:/Nueva carpeta/facturas_a_revisar"
files = [
    "CI0924882781.pdf",  # Vodafone
    "VodafoneOctubre2025.pdf",  # Vodafone
    "Vodafone010625_300625.pdf",  # Vodafone
]

db = SessionLocal()
uploaded = []

for filename in files:
    filepath = os.path.join(folder, filename)
    
    try:
        print(f"\n{'='*60}")
        print(f"Processing: {filename}")
        print('='*60)
        
        extractor = PDFExtractor(filepath)
        data = extractor.extract()
        
        print(f"Provider: {data.get('issuer_name') or 'Unknown'}")
        print(f"Invoice #: {data.get('invoice_number') or 'N/A'}")
        print(f"Total: {data.get('total_amount', 0):.2f} {data.get('currency')}")
        
        # Check for duplicates
        existing = db.query(models.Invoice).filter(
            models.Invoice.invoice_number == data.get("invoice_number")
        ).first()
        
        if existing:
            print(f"⚠️  Already exists, skipping...")
            continue
        
        # Create new invoice
        db_invoice = models.Invoice(
            **{k: v for k, v in data.items() if k != 'raw_text'},
            file_path=filepath,
            file_type="pdf",
            status="PROCESSED"
        )
        db.add(db_invoice)
        db.commit()
        db.refresh(db_invoice)
        
        uploaded.append({
            'file': filename,
            'provider': data.get('issuer_name'),
            'total': data.get('total_amount', 0)
        })
        
        print(f"✅ Saved! ID: {db_invoice.id}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()

db.close()

print(f"\n{'='*60}")
print(f"SUMMARY: Uploaded {len(uploaded)} new invoices")
print('='*60)
for inv in uploaded:
    print(f"  {inv['file']}: {inv['provider']} - {inv['total']:.2f} EUR")
