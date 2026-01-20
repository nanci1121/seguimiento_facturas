from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from . import Base
import enum
from datetime import datetime

class InvoiceStatus(str, enum.Enum):
    PENDING = "PENDING"
    PROCESSED = "PROCESSED"
    ERROR = "ERROR"
    PAID = "PAID"
    CANCELLED = "CANCELLED"

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, unique=True, index=True, nullable=True) # UUID for electronic invoices
    invoice_number = Column(String, unique=True, index=True) # Enforce uniqueness for duplicate prevention
    
    # Issuer / Receptor
    issuer_name = Column(String, index=True)
    issuer_tax_id = Column(String, index=True)
    receiver_name = Column(String, index=True)
    receiver_tax_id = Column(String, index=True)
    
    # Dates
    date_issued = Column(DateTime, index=True)
    date_due = Column(DateTime, index=True, nullable=True) # Expiration date
    date_created = Column(DateTime, default=datetime.utcnow)
    date_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Amounts
    subtotal = Column(Float, default=0.0)
    tax_amount = Column(Float, default=0.0) # IVA
    total_amount = Column(Float, default=0.0)
    currency = Column(String, default="MXN")
    
    # Payment details
    payment_method = Column(String, nullable=True) # e.g., Domiciliación
    payment_form = Column(String, nullable=True)
    
    # Metrics
    line_items_count = Column(Integer, default=0) # Lines count for KPI
    
    # Metadata
    status = Column(String, default="pending")
    file_path = Column(String)
    file_type = Column(String) # pdf, xml, png, jpg
    reprocessed_count = Column(Integer, default=0) # Track how many times it's been reprocessed
    
    # Audit
    raw_content = Column(String, nullable=True) # JSON or extracted text
    
    # Relationships
    notes = relationship("InvoiceNote", back_populates="invoice", cascade="all, delete-orphan")


class InvoiceNote(Base):
    __tablename__ = "invoice_notes"
    
    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id", ondelete="CASCADE"), nullable=False)
    
    # Note content
    content = Column(Text, nullable=False)
    
    # Metadata
    created_by = Column(String, default="admin")  # User who created the note
    date_created = Column(DateTime, default=datetime.utcnow)
    date_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    invoice = relationship("Invoice", back_populates="notes")

