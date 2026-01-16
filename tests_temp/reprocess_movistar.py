"""
Reprocess Movistar invoice with improved extractor.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database import SessionLocal, models

filepath = "d:/Nueva carpeta/facturas_a_revisar/Factura_movistar_1_20251001.pdf"

print("="*60)
print("Reprocessing Movistar Invoice")
print("="*60)

# Extract with improved Movistar strategy
extractor = PDFExtractor(filepath)
data = extractor.extract()

print("\nExtracted Data:")
print("-"*60)
for key, value in data.items():
    if key != 'raw_text':
        print(f"{key:20s}: {value}")

# Update existing invoice (ID 6)
db = SessionLocal()

try:
    existing = db.query(models.Invoice).filter(models.Invoice.id == 6).first()
    
    if existing:
        print(f"\n✅ Updating invoice ID {existing.id}...")
        for key, value in data.items():
            if value is not None and key != 'raw_text':
                setattr(existing, key, value)
        existing.status = "PROCESSED"
        db.commit()
        db.refresh(existing)
        print(f"✅ Updated successfully!")
        print(f"   Provider: {existing.issuer_name}")
        print(f"   Invoice #: {existing.invoice_number}")
        print(f"   Total: {existing.total_amount:.2f} {existing.currency}")
    else:
        print("\n❌ Invoice not found")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()

print("\n" + "="*60)
