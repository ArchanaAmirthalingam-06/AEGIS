
import os
import secrets

from dotenv import load_dotenv
from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


# ==========================================
# API KEY CONFIGURATION
# ==========================================

API_KEY = os.getenv("AEGIS_API_KEY")

API_KEY_HEADER = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# ==========================================
# API KEY AUTHENTICATION
# ==========================================

def verify_api_key(
    api_key: str = Security(API_KEY_HEADER)
):

    if not API_KEY:

        raise HTTPException(
            status_code=500,
            detail="API key is not configured"
        )

    if not api_key:

        raise HTTPException(
            status_code=401,
            detail="API key is missing"
        )

    if not secrets.compare_digest(
        api_key,
        API_KEY
    ):

        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )

    return True
