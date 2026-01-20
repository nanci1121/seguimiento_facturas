"""
Unit tests for app.database.models module.
"""
import pytest
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from app.database.models import Invoice, InvoiceNote, InvoiceStatus


class TestInvoiceModel:
    """Test suite for Invoice model."""
    
    @pytest.mark.unit
    def test_create_invoice_basic(self, db_session):
        """Test creating a basic invoice."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            issuer_name="Test Company",
            issuer_tax_id="TST123456ABC",
            receiver_name="Client Company",
            receiver_tax_id="CLI987654XYZ",
            date_issued=datetime(2024, 1, 15),
            subtotal=1000.00,
            tax_amount=160.00,
            total_amount=1160.00,
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        
        db_session.add(invoice)
        db_session.commit()
        
        assert invoice.id is not None
        assert invoice.invoice_number == "FAC-2024-001"
        assert invoice.total_amount == 1160.00
    
    @pytest.mark.unit
    def test_invoice_unique_uuid_constraint(self, db_session):
        """Test that UUID must be unique."""
        uuid = "A1B2C3D4-E5F6-7890-ABCD-EF1234567890"
        
        invoice1 = Invoice(
            invoice_number="FAC-001",
            uuid=uuid,
            total_amount=100.00,
            file_path="/uploads/invoice1.pdf",
            file_type="pdf"
        )
        db_session.add(invoice1)
        db_session.commit()
        
        # Try to create another invoice with same UUID
        invoice2 = Invoice(
            invoice_number="FAC-002",
            uuid=uuid,
            total_amount=200.00,
            file_path="/uploads/invoice2.pdf",
            file_type="pdf"
        )
        db_session.add(invoice2)
        
        with pytest.raises(IntegrityError):
            db_session.commit()
    
    @pytest.mark.unit
    def test_invoice_unique_number_constraint(self, db_session):
        """Test that invoice number must be unique."""
        invoice_number = "FAC-2024-001"
        
        invoice1 = Invoice(
            invoice_number=invoice_number,
            total_amount=100.00,
            file_path="/uploads/invoice1.pdf",
            file_type="pdf"
        )
        db_session.add(invoice1)
        db_session.commit()
        
        # Try to create another invoice with same number
        invoice2 = Invoice(
            invoice_number=invoice_number,
            total_amount=200.00,
            file_path="/uploads/invoice2.pdf",
            file_type="pdf"
        )
        db_session.add(invoice2)
        
        with pytest.raises(IntegrityError):
            db_session.commit()
    
    @pytest.mark.unit
    def test_invoice_default_values(self, db_session):
        """Test that default values are set correctly."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        
        db_session.add(invoice)
        db_session.commit()
        
        # Check defaults
        assert invoice.subtotal == 0.0
        assert invoice.tax_amount == 0.0
        assert invoice.total_amount == 0.0
        assert invoice.currency == "MXN"
        assert invoice.status == "pending"
        assert invoice.line_items_count == 0
        assert invoice.reprocessed_count == 0
        assert invoice.date_created is not None
        assert invoice.date_updated is not None
    
    @pytest.mark.unit
    def test_invoice_timestamps_auto_set(self, db_session):
        """Test that timestamps are automatically set."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        
        db_session.add(invoice)
        db_session.commit()
        
        assert invoice.date_created is not None
        assert invoice.date_updated is not None
        assert isinstance(invoice.date_created, datetime)
        assert isinstance(invoice.date_updated, datetime)
    
    @pytest.mark.unit
    def test_invoice_nullable_uuid(self, db_session):
        """Test that UUID can be null (for non-electronic invoices)."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            uuid=None,
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        
        db_session.add(invoice)
        db_session.commit()
        
        assert invoice.uuid is None
    
    @pytest.mark.unit
    def test_invoice_with_all_fields(self, db_session):
        """Test creating invoice with all fields populated."""
        invoice = Invoice(
            uuid="A1B2C3D4-E5F6-7890-ABCD-EF1234567890",
            invoice_number="FAC-2024-001",
            issuer_name="Test Company SA",
            issuer_tax_id="TST123456ABC",
            receiver_name="Client Company SL",
            receiver_tax_id="CLI987654XYZ",
            date_issued=datetime(2024, 1, 15, 10, 30),
            date_due=datetime(2024, 2, 15),
            subtotal=1000.00,
            tax_amount=160.00,
            total_amount=1160.00,
            currency="EUR",
            payment_method="PUE",
            payment_form="03",
            line_items_count=5,
            status="processed",
            file_path="/uploads/invoice.pdf",
            file_type="pdf",
            reprocessed_count=0,
            raw_content='{"extracted": "data"}'
        )
        
        db_session.add(invoice)
        db_session.commit()
        
        assert invoice.id is not None
        assert invoice.currency == "EUR"
        assert invoice.line_items_count == 5
        assert invoice.status == "processed"


class TestInvoiceNoteModel:
    """Test suite for InvoiceNote model."""
    
    @pytest.mark.unit
    def test_create_invoice_note(self, db_session):
        """Test creating an invoice note."""
        # First create an invoice
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        db_session.add(invoice)
        db_session.commit()
        
        # Create a note
        note = InvoiceNote(
            invoice_id=invoice.id,
            content="This is a test note",
            created_by="admin"
        )
        db_session.add(note)
        db_session.commit()
        
        assert note.id is not None
        assert note.invoice_id == invoice.id
        assert note.content == "This is a test note"
        assert note.created_by == "admin"
    
    @pytest.mark.unit
    def test_invoice_note_relationship(self, db_session):
        """Test relationship between Invoice and InvoiceNote."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        db_session.add(invoice)
        db_session.commit()
        
        note1 = InvoiceNote(
            invoice_id=invoice.id,
            content="First note"
        )
        note2 = InvoiceNote(
            invoice_id=invoice.id,
            content="Second note"
        )
        db_session.add_all([note1, note2])
        db_session.commit()
        
        # Access notes through relationship
        assert len(invoice.notes) == 2
        assert invoice.notes[0].content == "First note"
        assert invoice.notes[1].content == "Second note"
    
    @pytest.mark.unit
    def test_invoice_note_cascade_delete(self, db_session):
        """Test that notes are deleted when invoice is deleted."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        db_session.add(invoice)
        db_session.commit()
        
        note = InvoiceNote(
            invoice_id=invoice.id,
            content="Test note"
        )
        db_session.add(note)
        db_session.commit()
        
        invoice_id = invoice.id
        note_id = note.id
        
        # Delete invoice
        db_session.delete(invoice)
        db_session.commit()
        
        # Note should be deleted too
        deleted_note = db_session.query(InvoiceNote).filter_by(id=note_id).first()
        assert deleted_note is None
    
    @pytest.mark.unit
    def test_invoice_note_timestamps(self, db_session):
        """Test that note timestamps are set automatically."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        db_session.add(invoice)
        db_session.commit()
        
        note = InvoiceNote(
            invoice_id=invoice.id,
            content="Test note"
        )
        db_session.add(note)
        db_session.commit()
        
        assert note.date_created is not None
        assert note.date_updated is not None
        assert isinstance(note.date_created, datetime)
    
    @pytest.mark.unit
    def test_invoice_note_default_created_by(self, db_session):
        """Test that default created_by is 'admin'."""
        invoice = Invoice(
            invoice_number="FAC-2024-001",
            file_path="/uploads/invoice.pdf",
            file_type="pdf"
        )
        db_session.add(invoice)
        db_session.commit()
        
        note = InvoiceNote(
            invoice_id=invoice.id,
            content="Test note"
        )
        db_session.add(note)
        db_session.commit()
        
        assert note.created_by == "admin"
    
    @pytest.mark.unit
    def test_invoice_note_foreign_key_constraint(self, db_session):
        """Test that invoice_id must reference existing invoice."""
        # Try to create note with non-existent invoice_id
        note = InvoiceNote(
            invoice_id=99999,  # Non-existent
            content="Test note"
        )
        db_session.add(note)
        
        with pytest.raises(IntegrityError):
            db_session.commit()


class TestInvoiceStatus:
    """Test suite for InvoiceStatus enum."""
    
    @pytest.mark.unit
    def test_invoice_status_enum_values(self):
        """Test that InvoiceStatus enum has correct values."""
        assert InvoiceStatus.PENDING == "PENDING"
        assert InvoiceStatus.PROCESSED == "PROCESSED"
        assert InvoiceStatus.ERROR == "ERROR"
        assert InvoiceStatus.PAID == "PAID"
        assert InvoiceStatus.CANCELLED == "CANCELLED"
    
    @pytest.mark.unit
    def test_invoice_status_is_string_enum(self):
        """Test that InvoiceStatus inherits from str."""
        assert isinstance(InvoiceStatus.PENDING, str)
        assert isinstance(InvoiceStatus.PROCESSED, str)
