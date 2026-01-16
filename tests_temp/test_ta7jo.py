"""
Test enhanced Movistar extraction with TA7JO invoice.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor

filepath = "d:/Nueva carpeta/facturas_a_revisar/TA7JO0019975.pdf"

extractor = PDFExtractor(filepath)
data = extractor.extract()

print("=" * 60)
print("ENHANCED MOVISTAR EXTRACTION TEST")
print("=" * 60)
print(f"Provider detected: {extractor._detect_provider(data['raw_text'])}")
print(f"Issuer name: {data['issuer_name']}")
print(f"Invoice number: {data['invoice_number']}")
print(f"Date issued: {data['date_issued']}")
print(f"Total amount: {data['total_amount']} {data['currency']}")
print(f"Subtotal: {data['subtotal']}")
print(f"Tax amount: {data['tax_amount']}")
print(f"Payment method: {data['payment_method']}")
print(f"Line items count: {data['line_items_count']}")
print("=" * 60)
