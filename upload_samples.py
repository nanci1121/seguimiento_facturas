"""
Upload sample invoices from each provider to populate the dashboard.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database.models import Invoice, SessionLocal
from datetime import datetime
import os

def upload_invoice(filepath: str, description: str = ""):
    """Upload a single invoice to the database."""
    try:
        # Extract data
        extractor = PDFExtractor(filepath)
        data = extractor.extract()
        
        # Create database session
        db = SessionLocal()
        
        # Check if invoice already exists
        existing = db.query(Invoice).filter(
            Invoice.invoice_number == data['invoice_number']
        ).first()
        
        if existing:
            print(f"  ⚠️  {description} - Already exists (ID: {existing.id})")
            db.close()
            return existing.id
        
        # Create new invoice
        invoice = Invoice(
            invoice_number=data['invoice_number'],
            issuer_name=data['issuer_name'],
            date_issued=data['date_issued'],
            date_due=data.get('date_due'),
            total_amount=data['total_amount'],
            currency=data['currency'],
            subtotal=data.get('subtotal'),
            tax_amount=data.get('tax_amount'),
            payment_method=data.get('payment_method'),
            line_items_count=data.get('line_items_count', 0),
            status='PROCESSED'
        )
        
        db.add(invoice)
        db.commit()
        db.refresh(invoice)
        
        print(f"  ✅ {description}")
        print(f"      Invoice: {invoice.invoice_number} | Total: {invoice.total_amount} {invoice.currency}")
        
        db.close()
        return invoice.id
        
    except Exception as e:
        print(f"  ❌ {description} - ERROR: {str(e)}")
        return None

# Sample invoices to upload (one from each provider)
invoices_dir = "d:/Nueva carpeta/facturas_a_revisar"

sample_invoices = [
    ("01-09-25-Vodafone.pdf", "Vodafone - September 2025"),
    ("CI0924882781.pdf", "Vodafone - September 2024"),
    ("28-J5M0-099766.pdf", "Telefónica - October 2025"),
    ("TA7JO0019975.pdf", "Telefónica - TA7JO Series"),
    ("6297308_02112025_426610_TSOLMAN.pdf", "Acens - November 2025"),
]

print("=" * 80)
print("UPLOADING SAMPLE INVOICES TO DASHBOARD")
print("=" * 80)

uploaded_count = 0
for filename, description in sample_invoices:
    filepath = os.path.join(invoices_dir, filename)
    if os.path.exists(filepath):
        invoice_id = upload_invoice(filepath, description)
        if invoice_id:
            uploaded_count += 1
    else:
        print(f"  ❌ {description} - FILE NOT FOUND: {filename}")

print("=" * 80)
print(f"UPLOADED {uploaded_count}/{len(sample_invoices)} INVOICES")
print("=" * 80)
