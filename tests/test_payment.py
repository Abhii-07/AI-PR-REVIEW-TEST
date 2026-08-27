"""Tests for payment module — minimal coverage."""

from app.payment import process_payment


def test_process_payment_success():
    """Test successful payment."""
    result = process_payment(10.0, "4242424242424242", "123")
    assert result["status"] == "success"
