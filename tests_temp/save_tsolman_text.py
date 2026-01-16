"""
Extract and save raw text from TSOLMAN PDF to a file.
"""
import sys
sys.path.insert(0, 'backend/src')

import pdfplumber

filepath = "d:/Nueva carpeta/facturas_a_revisar/6297308_02112025_426610_TSOLMAN.pdf"

with pdfplumber.open(filepath) as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""

# Save to file
with open("tsolman_text.txt", "w", encoding="utf-8") as f:
    f.write(text)

print(f"Saved {len(text)} characters to tsolman_text.txt")
print("\nFirst 500 characters:")
print("="*60)
print(text[:500])
