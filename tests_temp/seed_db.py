import sqlite3
from datetime import datetime, timedelta
import random

def seed():
    conn = sqlite3.connect('facturas.db')
    cursor = conn.cursor()
    
    # Simple check for table existence (assuming Alembic ran)
    # If not, this might fail, but let's assume the app initialization created it.
    
    invoices = [
        ("F-2024-001", "Soluciones Tech S.A.", "ST123456789", "Admin User", "AU987654321", (datetime.now() - timedelta(days=5)).isoformat(), 1000.0, 160.0, 1160.0, "PROCESSED"),
        ("F-2024-002", "Distribuidora Global", "DG999888777", "Admin User", "AU987654321", (datetime.now() - timedelta(days=12)).isoformat(), 2500.0, 400.0, 2900.0, "PROCESSED"),
        ("F-2024-003", "Energía Norte", "EN111222333", "Admin User", "AU987654321", (datetime.now() - timedelta(days=20)).isoformat(), 1500.0, 240.0, 1740.0, "PROCESSED"),
        ("F-2024-004", "Servicios Cloud", "SC555666777", "Admin User", "AU987654321", (datetime.now() - timedelta(days=2)).isoformat(), 500.0, 80.0, 580.0, "PENDING"),
        ("F-2024-005", "Seguros Atlas", "SA444333222", "Admin User", "AU987654321", (datetime.now() - timedelta(days=35)).isoformat(), 3000.0, 480.0, 3480.0, "PAID"),
        ("F-2024-006", "Consultoría Alpha", "CA777888999", "Admin User", "AU987654321", (datetime.now() - timedelta(days=45)).isoformat(), 1200.0, 192.0, 1392.0, "PROCESSED"),
        ("F-2024-007", "Logística Express", "LE000111222", "Admin User", "AU987654321", (datetime.now() - timedelta(days=60)).isoformat(), 2200.0, 352.0, 2552.0, "PROCESSED"),
    ]
    
    for inv in invoices:
        cursor.execute("""
            INSERT INTO invoices (invoice_number, issuer_name, issuer_tax_id, receiver_name, receiver_tax_id, date_issued, subtotal, tax_amount, total_amount, currency, status, file_path, file_type, date_created)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'MXN', ?, 'demo_path', 'pdf', CURRENT_TIMESTAMP)
        """, inv)
        
    conn.commit()
    conn.close()
    print("Database seeded successfully with 7 invoices.")

if __name__ == "__main__":
    seed()
