"""
Analyze Movistar PDF structure.
"""
import sys
sys.path.insert(0, 'backend/src')

import pdfplumber

filepath = "d:/Nueva carpeta/facturas_a_revisar/Factura_movistar_1_20251001.pdf"

with pdfplumber.open(filepath) as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""

# Save to file
with open("movistar_text.txt", "w", encoding="utf-8") as f:
    f.write(text)

print(f"Saved {len(text)} characters to movistar_text.txt")
print("\nFirst 1000 characters:")
print("="*60)
print(text[:1000])
