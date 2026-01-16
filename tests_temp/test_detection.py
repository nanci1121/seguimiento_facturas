"""
Test provider detection for Movistar.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor

filepath = "d:/Nueva carpeta/facturas_a_revisar/Factura_movistar_1_20251001.pdf"

extractor = PDFExtractor(filepath)
data = extractor.extract()

print("Provider detected:", extractor._detect_provider(data['raw_text']))
print("Invoice number:", data['invoice_number'])
print("Total amount:", data['total_amount'])
print("Date issued:", data['date_issued'])
print("Issuer name:", data['issuer_name'])
