"""
Simplified test - just show provider detection and key fields for each invoice.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
import os

folder = "d:/Nueva carpeta/facturas_a_revisar"
files = sorted([f for f in os.listdir(folder) if f.endswith('.pdf')])

print("=" * 100)
print(f"{'FILENAME':<40} {'PROVIDER':<30} {'INVOICE #':<20} {'TOTAL':>10}")
print("=" * 100)

for filename in files:
    filepath = os.path.join(folder, filename)
    
    try:
        extractor = PDFExtractor(filepath)
        data = extractor.extract()
        
        provider = (data.get('issuer_name') or 'Unknown')[:28]
        invoice_num = (data.get('invoice_number') or 'N/A')[:18]
        total = data.get('total_amount', 0)
        
        print(f"{filename:<40} {provider:<30} {invoice_num:<20} {total:>10.2f} €")
        
    except Exception as e:
        print(f"{filename:<40} ERROR: {str(e)[:50]}")

print("=" * 100)
