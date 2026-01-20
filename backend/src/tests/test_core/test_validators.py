"""
Unit tests for app.core.validators module.
"""
import pytest
import os
from app.core.validators import (
    validate_file_extension,
    validate_file_size,
    get_safe_filename
)


class TestValidateFileExtension:
    """Test suite for validate_file_extension function."""
    
    @pytest.mark.unit
    def test_validate_file_extension_valid_pdf(self):
        """Test that PDF extension is valid."""
        assert validate_file_extension("invoice.pdf") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_valid_xml(self):
        """Test that XML extension is valid."""
        assert validate_file_extension("factura.xml") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_valid_jpg(self):
        """Test that JPG extension is valid."""
        assert validate_file_extension("scan.jpg") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_valid_png(self):
        """Test that PNG extension is valid."""
        assert validate_file_extension("image.png") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_invalid_exe(self):
        """Test that EXE extension is invalid."""
        assert validate_file_extension("malware.exe") is False
    
    @pytest.mark.unit
    def test_validate_file_extension_invalid_bat(self):
        """Test that BAT extension is invalid."""
        assert validate_file_extension("script.bat") is False
    
    @pytest.mark.unit
    def test_validate_file_extension_invalid_sh(self):
        """Test that SH extension is invalid."""
        assert validate_file_extension("script.sh") is False
    
    @pytest.mark.unit
    def test_validate_file_extension_case_insensitive_uppercase(self):
        """Test that uppercase extensions are valid."""
        assert validate_file_extension("INVOICE.PDF") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_case_insensitive_mixed(self):
        """Test that mixed case extensions are valid."""
        assert validate_file_extension("Document.XmL") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_no_extension(self):
        """Test that files without extension are invalid."""
        assert validate_file_extension("noextension") is False
    
    @pytest.mark.unit
    def test_validate_file_extension_multiple_dots(self):
        """Test files with multiple dots in name."""
        assert validate_file_extension("my.invoice.2024.pdf") is True
    
    @pytest.mark.unit
    def test_validate_file_extension_empty_string(self):
        """Test empty filename."""
        assert validate_file_extension("") is False


class TestValidateFileSize:
    """Test suite for validate_file_size function."""
    
    @pytest.mark.unit
    def test_validate_file_size_within_limit(self):
        """Test that file size within limit is valid."""
        # 5MB (within 10MB limit)
        assert validate_file_size(5 * 1024 * 1024) is True
    
    @pytest.mark.unit
    def test_validate_file_size_at_limit(self):
        """Test that file size exactly at limit is valid."""
        # Exactly 10MB
        assert validate_file_size(10485760) is True
    
    @pytest.mark.unit
    def test_validate_file_size_exceeds_limit(self):
        """Test that file size exceeding limit is invalid."""
        # 11MB (exceeds 10MB limit)
        assert validate_file_size(11 * 1024 * 1024) is False
    
    @pytest.mark.unit
    def test_validate_file_size_zero(self):
        """Test that zero size file is valid."""
        assert validate_file_size(0) is True
    
    @pytest.mark.unit
    def test_validate_file_size_small_file(self):
        """Test that small files are valid."""
        # 1KB
        assert validate_file_size(1024) is True
    
    @pytest.mark.unit
    def test_validate_file_size_just_over_limit(self):
        """Test that file just over limit is invalid."""
        # 10MB + 1 byte
        assert validate_file_size(10485761) is False


class TestGetSafeFilename:
    """Test suite for get_safe_filename function."""
    
    @pytest.mark.unit
    def test_get_safe_filename_normal(self):
        """Test sanitization of normal filename."""
        result = get_safe_filename("invoice_2024.pdf")
        assert result == "invoice-2024.pdf"
    
    @pytest.mark.unit
    def test_get_safe_filename_with_spaces(self):
        """Test sanitization of filename with spaces."""
        result = get_safe_filename("my invoice file.pdf")
        assert result == "my-invoice-file.pdf"
    
    @pytest.mark.unit
    def test_get_safe_filename_with_special_chars(self):
        """Test sanitization of filename with special characters."""
        result = get_safe_filename("invoice@#$%2024!.pdf")
        # Special chars should be removed or replaced
        assert ".pdf" in result
        assert "@" not in result
        assert "#" not in result
        assert "$" not in result
    
    @pytest.mark.unit
    def test_get_safe_filename_with_unicode(self):
        """Test sanitization of filename with Unicode characters."""
        result = get_safe_filename("factura_año_2024.xml")
        assert ".xml" in result
        # Should handle Spanish characters
        assert result == "factura-ano-2024.xml"
    
    @pytest.mark.unit
    def test_get_safe_filename_preserves_extension(self):
        """Test that file extension is preserved."""
        result = get_safe_filename("Test File.PDF")
        assert result.endswith(".PDF")
    
    @pytest.mark.unit
    def test_get_safe_filename_multiple_dots(self):
        """Test sanitization with multiple dots."""
        result = get_safe_filename("my.invoice.2024.pdf")
        assert result.endswith(".pdf")
    
    @pytest.mark.unit
    def test_get_safe_filename_parentheses(self):
        """Test sanitization of filename with parentheses."""
        result = get_safe_filename("invoice (copy).pdf")
        assert ".pdf" in result
        assert "(" not in result
        assert ")" not in result
