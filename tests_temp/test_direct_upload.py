"""
Direct upload test bypassing the API to debug the issue.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
from app.database import SessionLocal, models
from datetime import datetime

# Extract data
pdf_path = "backend/src/uploads/pending/vodafone_test.pdf"
extractor = PDFExtractor(pdf_path)
data = extractor.extract()

print("Extracted data:")
for k, v in data.items():
    if k != 'raw_text':
        print(f"  {k}: {v}")

# Try to save to database
db = SessionLocal()

try:
    # Check for duplicates
    existing = db.query(models.Invoice).filter(
        models.Invoice.invoice_number == data.get("invoice_number")
    ).first()
    
    if existing:
        print(f"\nInvoice {data.get('invoice_number')} already exists, updating...")
        for key, value in data.items():
            if value is not None and key != 'raw_text':
                setattr(existing, key, value)
        existing.status = "PROCESSED"
        db_invoice = existing
    else:
        print(f"\nCreating new invoice {data.get('invoice_number')}...")
        db_invoice = models.Invoice(
            **{k: v for k, v in data.items() if k != 'raw_text'},
            file_path=pdf_path,
            file_type="pdf",
            status="PROCESSED"
        )
        db.add(db_invoice)
    
    db.commit()
    db.refresh(db_invoice)
    print(f"\n✅ Invoice saved successfully! ID: {db_invoice.id}")
    
except Exception as e:
    print(f"\n❌ Error saving to database: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()
