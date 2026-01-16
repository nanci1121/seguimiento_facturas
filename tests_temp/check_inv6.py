"""
Quick check of invoice ID 6 in database.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.database import SessionLocal, models

db = SessionLocal()
inv = db.query(models.Invoice).filter(models.Invoice.id == 6).first()

if inv:
    print(f"Invoice ID 6:")
    print(f"  Provider: {inv.issuer_name}")
    print(f"  Number: {inv.invoice_number}")
    print(f"  Total: {inv.total_amount} {inv.currency}")
    print(f"  Date: {inv.date_issued}")
else:
    print("Invoice ID 6 not found")

db.close()
