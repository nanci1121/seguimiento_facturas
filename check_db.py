import sqlite3

conn = sqlite3.connect('facturas.db')
cursor = conn.cursor()

# Count total invoices
cursor.execute('SELECT COUNT(*) FROM invoices')
total = cursor.fetchone()[0]
print(f'Total facturas en la base de datos: {total}')
print('-' * 80)

# Show all invoices
cursor.execute('SELECT id, invoice_number, issuer_name, total_amount, date_issued, status FROM invoices')
for row in cursor.fetchall():
    print(f'ID: {row[0]}')
    print(f'  Número: {row[1]}')
    print(f'  Emisor: {row[2]}')
    print(f'  Total: ${row[3]}')
    print(f'  Fecha: {row[4]}')
    print(f'  Estado: {row[5]}')
    print('-' * 80)

conn.close()
