"""
Quick test script to verify the generic invoice extractor works correctly.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
import json

# Test with one of the Vodafone invoices
pdf_path = "d:/Nueva carpeta/facturas_a_revisar/01-09-25-Vodafone.pdf"

print("=" * 60)
print("TESTING GENERIC INVOICE EXTRACTOR")
print("=" * 60)
print(f"\nProcessing: {pdf_path}\n")

extractor = PDFExtractor(pdf_path)
data = extractor.extract()

# Remove raw_text for cleaner output
if 'raw_text' in data:
    data['raw_text'] = f"[{len(data['raw_text'])} characters]"

print("EXTRACTED DATA:")
print("-" * 60)
for key, value in data.items():
    if key != 'raw_text':
        print(f"{key:20s}: {value}")

print("\n" + "=" * 60)
print("VERIFICATION:")
print("=" * 60)
print(f"✓ Provider detected: {'Vodafone' if 'Vodafone' in (data.get('issuer_name') or '') else 'Generic'}")
print(f"✓ Invoice number:    {data.get('invoice_number') or 'NOT FOUND'}")
print(f"✓ Total amount:      {data.get('total_amount') or 0:.2f} {data.get('currency')}")
print(f"✓ Due date:          {data.get('date_due') or 'NOT FOUND'}")
print(f"✓ Line count:        {data.get('line_items_count') or 0}")
print("=" * 60)
