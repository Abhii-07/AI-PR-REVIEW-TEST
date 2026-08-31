"""Application configuration."""

import os


# SECURITY ISSUE: Hardcoded database credentials (line ~6)
DATABASE_PASSWORD = "p@ssw0rd123"
REDIS_PASSWORD = "redis_secret_456"

# SECURITY ISSUE: Hardcoded JWT secret (line ~10)
JWT_SECRET = "my_jwt_secret_key_that_is_too_short"
ALGORITHM = "HS256"

# API Keys
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def get_database_url() -> str:
    """Build database URL from config."""
    return f"postgresql://admin:{DATABASE_PASSWORD}@localhost:5432/sentinel"


def get_config() -> dict:
    """Return all config as dict."""
    return {
        "database_url": get_database_url(),
        "redis_password": REDIS_PASSWORD,
        "jwt_secret": JWT_SECRET,
        "aws_access_key": AWS_ACCESS_KEY,
    }
