"""Tests for auth module — intentionally incomplete."""

from app.auth import authenticate, hash_password


def test_hash_password():
    """Test password hashing."""
    result = hash_password("test123")
    assert isinstance(result, str)
    assert len(result) == 32


def test_hash_password_different():
    """Different inputs produce different hashes."""
    h1 = hash_password("password1")
    h2 = hash_password("password2")
    assert h1 != h2


def test_authenticate_valid():
    """Test valid authentication."""
    result = authenticate("admin", "password")
    assert result is True
