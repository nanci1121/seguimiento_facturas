"""
Test extraction for all 15 invoices from the 3 priority providers.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
import os

invoices_dir = "d:/Nueva carpeta/facturas_a_revisar"

# Categorize invoices by provider
providers_invoices = {
    "Vodafone": [
        "01-09-25-Vodafone.pdf",
        "CI0924882781.pdf",
        "Vodafone010625_300625.pdf",
        "VodafoneOctubre2025.pdf"
    ],
    "Telefónica": [
        "28-J5M0-099766.pdf",
        "Factura_movistar_1_20251001.pdf",
        "TA7JO0019972.pdf",
        "TA7JO0019973.pdf",
        "TA7JO0019974.pdf",
        "TA7JO0019975.pdf",
        "TA7JO0019976.pdf",
        "TA7JO0019977.pdf",
        "TA7JO0019978.pdf"
    ],
    "Acens": [
        "6297308_01112025_425870_TSOLMAN.pdf",
        "6297308_02112025_426610_TSOLMAN.pdf"
    ]
}

print("=" * 80)
print("TESTING EXTRACTION FOR 3 PRIORITY PROVIDERS")
print("=" * 80)

results = {"success": 0, "failed": 0, "details": []}

for provider, invoices in providers_invoices.items():
    print(f"\n{'='*80}")
    print(f"PROVIDER: {provider} ({len(invoices)} invoices)")
    print(f"{'='*80}")
    
    for invoice_file in invoices:
        filepath = os.path.join(invoices_dir, invoice_file)
        if not os.path.exists(filepath):
            print(f"  ❌ {invoice_file} - FILE NOT FOUND")
            results["failed"] += 1
            continue
        
        try:
            extractor = PDFExtractor(filepath)
            data = extractor.extract()
            
            detected = extractor._detect_provider(data['raw_text'])
            inv_num = data.get('invoice_number', 'N/A')
            total = data.get('total_amount', 0.0)
            issuer = data.get('issuer_name', 'Unknown')
            
            status = "✅" if detected == provider else "⚠️"
            print(f"  {status} {invoice_file}")
            print(f"      Detected: {detected} | Invoice: {inv_num} | Total: {total} EUR | Issuer: {issuer}")
            
            results["success"] += 1
            results["details"].append({
                "file": invoice_file,
                "expected": provider,
                "detected": detected,
                "invoice_number": inv_num,
                "total": total
            })
        except Exception as e:
            print(f"  ❌ {invoice_file} - ERROR: {str(e)}")
            results["failed"] += 1

print(f"\n{'='*80}")
print(f"SUMMARY: {results['success']} successful, {results['failed']} failed")
print(f"{'='*80}")
