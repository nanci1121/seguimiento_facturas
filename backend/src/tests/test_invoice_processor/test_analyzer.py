"""
Unit tests for app.invoice_processor.analyzer module.
"""
import pytest
import os
import tempfile
from app.invoice_processor.analyzer import InvoiceAnalyzer


class TestInvoiceAnalyzer:
    """Test suite for InvoiceAnalyzer class."""
    
    @pytest.mark.unit
    def test_process_file_xml(self):
        """Test processing of XML file."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00">
    <cfdi:Emisor Nombre="Test Company" Rfc="TST123456ABC"/>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            result = InvoiceAnalyzer.process_file(temp_path)
            
            assert result is not None
            assert isinstance(result, dict)
            assert result["invoice_number"] == "12345"
            assert result["issuer_name"] == "Test Company"
            assert result["subtotal"] == 1000.00
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_process_file_pdf(self, sample_pdf_path):
        """Test processing of PDF file."""
        if not os.path.exists(sample_pdf_path):
            pytest.skip("Sample PDF file not found")
        
        result = InvoiceAnalyzer.process_file(sample_pdf_path)
        
        # Should return a dict (even if empty or with extracted data)
        assert result is not None
        assert isinstance(result, dict)
    
    @pytest.mark.unit
    def test_process_file_unsupported_format(self):
        """Test processing of unsupported file format."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("This is a text file, not an invoice")
            temp_path = f.name
        
        try:
            result = InvoiceAnalyzer.process_file(temp_path)
            
            # Should return empty dict for unsupported formats
            assert result is not None
            assert isinstance(result, dict)
            assert result == {}
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_process_file_case_insensitive_extension(self):
        """Test that file extension detection is case insensitive."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="99999" 
                   SubTotal="500.00" 
                   Total="580.00">
</cfdi:Comprobante>"""
        
        # Test with uppercase extension
        with tempfile.NamedTemporaryFile(mode='w', suffix='.XML', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            result = InvoiceAnalyzer.process_file(temp_path)
            
            # Should process XML regardless of case
            assert result is not None
            assert isinstance(result, dict)
            assert result["invoice_number"] == "99999"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_process_file_jpg_returns_empty(self):
        """Test that JPG files return empty dict (OCR not implemented)."""
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
            f.write(b'\xFF\xD8\xFF\xE0')  # JPEG header
            temp_path = f.name
        
        try:
            result = InvoiceAnalyzer.process_file(temp_path)
            
            # OCR not implemented, should return empty dict
            assert result == {}
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_process_file_png_returns_empty(self):
        """Test that PNG files return empty dict (OCR not implemented)."""
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            f.write(b'\x89PNG\r\n\x1a\n')  # PNG header
            temp_path = f.name
        
        try:
            result = InvoiceAnalyzer.process_file(temp_path)
            
            # OCR not implemented, should return empty dict
            assert result == {}
        finally:
            os.unlink(temp_path)
