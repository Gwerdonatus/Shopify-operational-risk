import time
import jwt
from django.conf import settings

def make_dev_session_token(shop_domain: str) -> str:
    """
    Dev-only Shopify-like session token.
    HS256 signed with SHOPIFY_API_SECRET and aud=SHOPIFY_API_KEY.
    """
    now = int(time.time())

    payload = {
        "iss": f"https://{shop_domain}/admin",
        "dest": f"https://{shop_domain}",
        "aud": settings.SHOPIFY_API_KEY,
        "sub": "dev-user",
        "exp": now + 60 * 15,  # 15 minutes
        "nbf": now - 5,
        "iat": now,
    }

    return jwt.encode(payload, settings.SHOPIFY_API_SECRET, algorithm="HS256")
