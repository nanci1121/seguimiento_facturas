"""
Upload Movistar invoice to test multi-provider extraction.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database import SessionLocal, models

filepath = "d:/Nueva carpeta/facturas_a_revisar/Factura_movistar_1_20251001.pdf"

print("="*60)
print("Processing Movistar Invoice")
print("="*60)

# Extract data
extractor = PDFExtractor(filepath)
data = extractor.extract()

print("\nExtracted Data:")
print("-"*60)
for key, value in data.items():
    if key != 'raw_text':
        print(f"{key:20s}: {value}")

# Save to database
db = SessionLocal()

try:
    # Check for duplicates
    existing = None
    if data.get("invoice_number"):
        existing = db.query(models.Invoice).filter(
            models.Invoice.invoice_number == data.get("invoice_number")
        ).first()
    
    if existing:
        print(f"\n⚠️  Invoice {data.get('invoice_number')} already exists, updating...")
        for key, value in data.items():
            if value is not None and key != 'raw_text':
                setattr(existing, key, value)
        existing.status = "PROCESSED"
        db_invoice = existing
    else:
        print(f"\n✅ Creating new invoice...")
        db_invoice = models.Invoice(
            **{k: v for k, v in data.items() if k != 'raw_text'},
            file_path=filepath,
            file_type="pdf",
            status="PROCESSED"
        )
        db.add(db_invoice)
    
    db.commit()
    db.refresh(db_invoice)
    print(f"✅ Invoice saved successfully! ID: {db_invoice.id}")
    print(f"   Provider: {db_invoice.issuer_name or 'Unknown'}")
    print(f"   Invoice #: {db_invoice.invoice_number or 'N/A'}")
    print(f"   Total: {db_invoice.total_amount:.2f} {db_invoice.currency}")
    print(f"   Date: {db_invoice.date_issued or 'N/A'}")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()

print("\n" + "="*60)
