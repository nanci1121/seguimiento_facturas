"""Extract text from TA7JO invoice for analysis."""
import pdfplumber

filepath = "d:/Nueva carpeta/facturas_a_revisar/TA7JO0019975.pdf"

with pdfplumber.open(filepath) as pdf:
    all_text = ""
    for page in pdf.pages:
        all_text += page.extract_text() + "\n"

# Save to file
with open("ta7jo_text.txt", "w", encoding="utf-8") as f:
    f.write(all_text)

print(f"Text extracted ({len(all_text)} chars)")
print("\nFirst 500 characters:")
print(all_text[:500])
