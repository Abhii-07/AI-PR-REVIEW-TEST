"""Payment processing module."""

import os
import json
import requests


# SECURITY ISSUE: Hardcoded Stripe key (line ~9)
STRIPE_SECRET_KEY = "sk_live_abcdefghijklmnop1234567890"


def process_payment(amount: float, card_number: str, cvv: str) -> dict:
    """Process a credit card payment."""
    # QUALITY ISSUE: Deep nesting (line ~14)
    if amount > 0:
        if card_number:
            if len(card_number) == 16:
                if cvv:
                    if len(cvv) == 3:
                        # SECURITY ISSUE: No input sanitization, SSRF potential (line ~19)
                        response = requests.post(
                            "https://api.stripe.com/v1/charges",
                            auth=(STRIPE_SECRET_KEY, ""),
                            data={
                                "amount": int(amount * 100),
                                "currency": "usd",
                                "source": card_number,
                            },
                            timeout=30,
                        )
                        return {"status": "success", "response": response.json()}
                    else:
                        return {"status": "error", "message": "Invalid CVV"}
                else:
                    return {"status": "error", "message": "CVV required"}
            else:
                return {"status": "error", "message": "Invalid card number"}
        else:
            return {"status": "error", "message": "Card number required"}
    else:
        return {"status": "error", "message": "Amount must be positive"}


def refund_payment(transaction_id: str) -> dict:
    """Refund a payment — no auth check."""
    # QUALITY ISSUE: No authentication/authorization check
    response = requests.post(
        f"https://api.stripe.com/v1/refunds/{transaction_id}",
        auth=(STRIPE_SECRET_KEY, ""),
        timeout=30,
    )
    return response.json()


# QUALITY ISSUE: God function, too many parameters
def create_invoice(customer_id, items, discount, tax_rate, shipping, payment_terms, notes, currency="USD", send_email=True, cc_finance=True):
    """Create an invoice with many parameters."""
    subtotal = sum(item["price"] * item["qty"] for item in items)
    discount_amount = subtotal * (discount / 100)
    tax_amount = (subtotal - discount_amount) * (tax_rate / 100)
    total = subtotal - discount_amount + tax_amount + shipping

    invoice = {
        "customer_id": customer_id,
        "items": items,
        "subtotal": subtotal,
        "discount": discount_amount,
        "tax": tax_amount,
        "shipping": shipping,
        "total": total,
        "currency": currency,
        "terms": payment_terms,
        "notes": notes,
    }

    if send_email:
        pass  # TODO: send email

    if cc_finance:
        pass  # TODO: cc finance

    return invoice
