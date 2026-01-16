"""
Reprocess TSOLMAN invoice with the improved extractor.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database import SessionLocal, models

filepath = "d:/Nueva carpeta/facturas_a_revisar/6297308_02112025_426610_TSOLMAN.pdf"

print("="*60)
print("Reprocessing TSOLMAN Invoice with Improved Extractor")
print("="*60)

# Extract data with new TSOLMAN strategy
extractor = PDFExtractor(filepath)
data = extractor.extract()

print("\nExtracted Data:")
print("-"*60)
for key, value in data.items():
    if key != 'raw_text':
        print(f"{key:20s}: {value}")

# Update existing invoice in database
db = SessionLocal()

try:
    # Find the existing TSOLMAN invoice (ID 5 or invoice_number "Factura")
    existing = db.query(models.Invoice).filter(
        models.Invoice.id == 5
    ).first()
    
    if existing:
        print(f"\n✅ Updating existing invoice ID {existing.id}...")
        for key, value in data.items():
            if value is not None and key != 'raw_text':
                setattr(existing, key, value)
        existing.status = "PROCESSED"
        db.commit()
        db.refresh(existing)
        print(f"✅ Invoice updated successfully!")
        print(f"   Provider: {existing.issuer_name}")
        print(f"   Invoice #: {existing.invoice_number}")
        print(f"   Total: {existing.total_amount:.2f} {existing.currency}")
        print(f"   Date: {existing.date_issued}")
    else:
        print("\n❌ Invoice ID 5 not found")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()

print("\n" + "="*60)
