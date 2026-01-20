"""
Unit tests for app.core.security module.
"""
import pytest
from datetime import timedelta, datetime
from jose import jwt
from app.core.security import (
    create_access_token,
    verify_password,
    get_password_hash,
    ALGORITHM
)


class TestPasswordHashing:
    """Test suite for password hashing functions."""
    
    @pytest.mark.unit
    def test_get_password_hash_returns_hash(self):
        """Test that password hashing returns a hash string."""
        password = "mySecurePassword123"
        hashed = get_password_hash(password)
        
        assert hashed is not None
        assert isinstance(hashed, str)
        assert hashed != password  # Hash should be different from plain password
        assert len(hashed) > 20  # Bcrypt hashes are long
    
    @pytest.mark.unit
    def test_get_password_hash_different_for_same_password(self):
        """Test that same password produces different hashes (salt)."""
        password = "mySecurePassword123"
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)
        
        # Due to salt, hashes should be different
        assert hash1 != hash2
    
    @pytest.mark.unit
    def test_verify_password_correct(self):
        """Test password verification with correct password."""
        password = "mySecurePassword123"
        hashed = get_password_hash(password)
        
        assert verify_password(password, hashed) is True
    
    @pytest.mark.unit
    def test_verify_password_incorrect(self):
        """Test password verification with incorrect password."""
        password = "mySecurePassword123"
        wrong_password = "wrongPassword456"
        hashed = get_password_hash(password)
        
        assert verify_password(wrong_password, hashed) is False
    
    @pytest.mark.unit
    def test_verify_password_case_sensitive(self):
        """Test that password verification is case sensitive."""
        password = "MyPassword"
        hashed = get_password_hash(password)
        
        assert verify_password("mypassword", hashed) is False
        assert verify_password("MYPASSWORD", hashed) is False
    
    @pytest.mark.unit
    def test_verify_password_empty_password(self):
        """Test verification with empty password."""
        password = "validPassword"
        hashed = get_password_hash(password)
        
        assert verify_password("", hashed) is False


class TestAccessToken:
    """Test suite for JWT access token functions."""
    
    @pytest.mark.unit
    def test_create_access_token_default_expiry(self, test_settings):
        """Test token creation with default expiration."""
        data = {"sub": "user@example.com"}
        token = create_access_token(data)
        
        assert token is not None
        assert isinstance(token, str)
        
        # Decode and verify
        decoded = jwt.decode(
            token,
            test_settings.JWT_SECRET,
            algorithms=[ALGORITHM]
        )
        assert decoded["sub"] == "user@example.com"
        assert "exp" in decoded
    
    @pytest.mark.unit
    def test_create_access_token_custom_expiry(self, test_settings):
        """Test token creation with custom expiration."""
        data = {"sub": "user@example.com"}
        expires_delta = timedelta(minutes=30)
        token = create_access_token(data, expires_delta=expires_delta)
        
        decoded = jwt.decode(
            token,
            test_settings.JWT_SECRET,
            algorithms=[ALGORITHM]
        )
        
        # Verify expiration is approximately 30 minutes from now
        exp_timestamp = decoded["exp"]
        expected_exp = datetime.utcnow() + expires_delta
        
        # Allow 5 seconds tolerance
        assert abs(exp_timestamp - expected_exp.timestamp()) < 5
    
    @pytest.mark.unit
    def test_create_access_token_payload_preserved(self, test_settings):
        """Test that token payload data is preserved."""
        data = {
            "sub": "user@example.com",
            "role": "admin",
            "user_id": 123
        }
        token = create_access_token(data)
        
        decoded = jwt.decode(
            token,
            test_settings.JWT_SECRET,
            algorithms=[ALGORITHM]
        )
        
        assert decoded["sub"] == "user@example.com"
        assert decoded["role"] == "admin"
        assert decoded["user_id"] == 123
    
    @pytest.mark.unit
    def test_create_access_token_does_not_modify_original_data(self):
        """Test that creating token doesn't modify original data dict."""
        data = {"sub": "user@example.com"}
        original_keys = set(data.keys())
        
        create_access_token(data)
        
        # Original data should not have 'exp' added
        assert set(data.keys()) == original_keys
        assert "exp" not in data
    
    @pytest.mark.unit
    def test_create_access_token_with_empty_data(self, test_settings):
        """Test token creation with empty data."""
        data = {}
        token = create_access_token(data)
        
        decoded = jwt.decode(
            token,
            test_settings.JWT_SECRET,
            algorithms=[ALGORITHM]
        )
        
        # Should still have expiration
        assert "exp" in decoded
    
    @pytest.mark.unit
    def test_token_expiration_format(self, test_settings):
        """Test that token expiration is in correct format."""
        data = {"sub": "user@example.com"}
        token = create_access_token(data)
        
        decoded = jwt.decode(
            token,
            test_settings.JWT_SECRET,
            algorithms=[ALGORITHM]
        )
        
        # Expiration should be a timestamp (number)
        assert isinstance(decoded["exp"], (int, float))
        
        # Should be in the future
        assert decoded["exp"] > datetime.utcnow().timestamp()
