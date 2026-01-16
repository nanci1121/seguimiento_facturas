"""
Extract raw text from TSOLMAN PDF to analyze its structure.
"""
import sys
sys.path.insert(0, 'backend/src')

import pdfplumber

filepath = "d:/Nueva carpeta/facturas_a_revisar/6297308_02112025_426610_TSOLMAN.pdf"

with pdfplumber.open(filepath) as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""

print("="*60)
print("TSOLMAN PDF RAW TEXT")
print("="*60)
print(text[:2000])  # First 2000 characters
print("\n...")
print("\n" + "="*60)
print(f"Total length: {len(text)} characters")
