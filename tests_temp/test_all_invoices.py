"""
Test all invoices in facturas_a_revisar to verify multi-provider support.
"""
import sys
sys.path.insert(0, 'backend/src')

from app.invoice_processor.extractor import PDFExtractor
import os

folder = "d:/Nueva carpeta/facturas_a_revisar"
files = [f for f in os.listdir(folder) if f.endswith('.pdf')]

print("=" * 80)
print("TESTING MULTI-PROVIDER INVOICE EXTRACTION")
print("=" * 80)
print(f"\nFound {len(files)} invoices to process\n")

results = []

for filename in files:
    filepath = os.path.join(folder, filename)
    print(f"\n{'='*80}")
    print(f"Processing: {filename}")
    print("=" * 80)
    
    try:
        extractor = PDFExtractor(filepath)
        data = extractor.extract()
        
        results.append({
            'file': filename,
            'provider': data.get('issuer_name') or 'Unknown',
            'invoice_number': data.get('invoice_number') or 'N/A',
            'total': data.get('total_amount', 0),
            'currency': data.get('currency', 'EUR'),
            'date_issued': data.get('date_issued'),
            'date_due': data.get('date_due'),
            'success': True
        })
        
        print(f"✓ Provider:        {data.get('issuer_name') or 'UNKNOWN'}")
        print(f"✓ Invoice #:       {data.get('invoice_number') or 'NOT FOUND'}")
        print(f"✓ Total:           {data.get('total_amount', 0):.2f} {data.get('currency')}")
        print(f"✓ Issued:          {data.get('date_issued') or 'N/A'}")
        print(f"✓ Due:             {data.get('date_due') or 'N/A'}")
        print(f"✓ Payment Method:  {data.get('payment_method') or 'N/A'}")
        
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        results.append({
            'file': filename,
            'success': False,
            'error': str(e)
        })

print("\n" + "=" * 80)
print("SUMMARY BY PROVIDER")
print("=" * 80)

providers = {}
for r in results:
    if r['success']:
        prov = r['provider']
        if prov not in providers:
            providers[prov] = {'count': 0, 'total': 0}
        providers[prov]['count'] += 1
        providers[prov]['total'] += r['total']

for prov, stats in providers.items():
    print(f"\n{prov}:")
    print(f"  - Invoices: {stats['count']}")
    print(f"  - Total:    {stats['total']:.2f} EUR")

print("\n" + "=" * 80)
