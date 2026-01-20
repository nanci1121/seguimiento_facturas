"""
Unit tests for app.invoice_processor.parser module.
"""
import pytest
import os
import tempfile
from datetime import datetime
from lxml import etree
from app.invoice_processor.parser import XMLParser


class TestXMLParser:
    """Test suite for XMLParser class."""
    
    @pytest.mark.unit
    def test_parse_valid_cfdi_40(self, sample_xml_path):
        """Test parsing of valid CFDI 4.0 XML."""
        if not os.path.exists(sample_xml_path):
            pytest.skip("Sample XML file not found")
        
        parser = XMLParser(sample_xml_path)
        result = parser.parse()
        
        assert result is not None
        assert isinstance(result, dict)
        assert "uuid" in result
        assert "invoice_number" in result
        assert "total_amount" in result
    
    @pytest.mark.unit
    def test_parse_extracts_uuid(self):
        """Test that UUID is correctly extracted from TimbreFiscalDigital."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   xmlns:tfd="http://www.sat.gob.mx/TimbreFiscalDigital"
                   Folio="12345" SubTotal="1000.00" Total="1160.00">
    <cfdi:Complemento>
        <tfd:TimbreFiscalDigital UUID="A1B2C3D4-E5F6-7890-ABCD-EF1234567890"/>
    </cfdi:Complemento>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["uuid"] == "A1B2C3D4-E5F6-7890-ABCD-EF1234567890"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_extracts_issuer_data(self):
        """Test that issuer data is correctly extracted."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" SubTotal="1000.00" Total="1160.00">
    <cfdi:Emisor Nombre="Empresa Test SA" Rfc="ETE123456ABC"/>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["issuer_name"] == "Empresa Test SA"
            assert result["issuer_tax_id"] == "ETE123456ABC"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_extracts_receiver_data(self):
        """Test that receiver data is correctly extracted."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" SubTotal="1000.00" Total="1160.00">
    <cfdi:Receptor Nombre="Cliente Test SL" Rfc="CTE987654XYZ"/>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["receiver_name"] == "Cliente Test SL"
            assert result["receiver_tax_id"] == "CTE987654XYZ"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_extracts_amounts(self):
        """Test that amounts are correctly extracted and converted to float."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.50" 
                   Total="1160.58"
                   Moneda="EUR">
    <cfdi:Impuestos TotalImpuestosTrasladados="160.08"/>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["subtotal"] == 1000.50
            assert result["total_amount"] == 1160.58
            assert result["tax_amount"] == 160.08
            assert result["currency"] == "EUR"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_extracts_payment_info(self):
        """Test that payment method and form are extracted."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00"
                   MetodoPago="PUE"
                   FormaPago="03">
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["payment_method"] == "PUE"
            assert result["payment_form"] == "03"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_extracts_date(self):
        """Test that date is correctly parsed."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00"
                   Fecha="2024-01-15T10:30:00">
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["date_issued"] is not None
            assert isinstance(result["date_issued"], datetime)
            assert result["date_issued"].year == 2024
            assert result["date_issued"].month == 1
            assert result["date_issued"].day == 15
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_invalid_xml(self):
        """Test handling of malformed XML."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4">
    <cfdi:Emisor>
    <!-- Missing closing tag -->
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            # Should handle error gracefully and return default structure
            result = parser.parse()
            
            # Should return dict with None/default values
            assert isinstance(result, dict)
            assert result["uuid"] is None
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_missing_optional_fields(self):
        """Test parsing XML with missing optional fields."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00">
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            # Should have basic amounts
            assert result["subtotal"] == 1000.00
            assert result["total_amount"] == 1160.00
            
            # Optional fields should be None or default
            assert result["uuid"] is None
            assert result["issuer_name"] is None
            assert result["payment_method"] is None
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_cfdi_33_namespace(self):
        """Test parsing CFDI 3.3 with different namespace."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/3" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00">
    <cfdi:Emisor Nombre="Empresa 33" Rfc="EMP330101ABC"/>
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            # Should handle CFDI 3.3 namespace
            assert result["issuer_name"] == "Empresa 33"
            assert result["issuer_tax_id"] == "EMP330101ABC"
        finally:
            os.unlink(temp_path)
    
    @pytest.mark.unit
    def test_parse_default_currency(self):
        """Test that default currency is MXN when not specified."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<cfdi:Comprobante xmlns:cfdi="http://www.sat.gob.mx/cfd/4" 
                   Folio="12345" 
                   SubTotal="1000.00" 
                   Total="1160.00">
</cfdi:Comprobante>"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-8') as f:
            f.write(xml_content)
            temp_path = f.name
        
        try:
            parser = XMLParser(temp_path)
            result = parser.parse()
            
            assert result["currency"] == "MXN"
        finally:
            os.unlink(temp_path)
