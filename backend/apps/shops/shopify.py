import hashlib, hmac, urllib.parse
from typing import Dict, Optional
import jwt, requests
from django.conf import settings

SHOPIFY_AUTH_URL="https://{shop}/admin/oauth/authorize"
SHOPIFY_TOKEN_URL="https://{shop}/admin/oauth/access_token"

def verify_hmac(params: Dict[str,str], secret: str) -> bool:
  hmac_received=params.get("hmac","")
  filtered={k:v for k,v in params.items() if k not in ("hmac","signature")}
  message=urllib.parse.urlencode(sorted(filtered.items()))
  digest=hmac.new(secret.encode("utf-8"), message.encode("utf-8"), hashlib.sha256).hexdigest()
  return hmac.compare_digest(digest, hmac_received)

def build_oauth_url(shop:str, redirect_uri:str, state:str, scopes:str)->str:
  q=urllib.parse.urlencode({
    "client_id":settings.SHOPIFY_API_KEY,
    "scope":scopes,
    "redirect_uri":redirect_uri,
    "state":state,
  })
  return f"{SHOPIFY_AUTH_URL.format(shop=shop)}?{q}"

import requests
from django.conf import settings

def exchange_code_for_token(shop: str, code: str) -> str:
    url = f"https://{shop}/admin/oauth/access_token"
    payload = {
        "client_id": settings.SHOPIFY_API_KEY,
        "client_secret": settings.SHOPIFY_API_SECRET,
        "code": code,
    }

    # ✅ use form data
    r = requests.post(url, data=payload, timeout=30)

    if r.status_code >= 400:
        try:
            detail = r.json()
        except Exception:
            detail = {"raw": r.text}
        raise Exception(f"Shopify token exchange failed ({r.status_code}): {detail}")

    data = r.json()
    token = data.get("access_token")
    if not token:
        raise Exception(f"Shopify token exchange missing access_token: {data}")
    return token


def verify_session_token(token:str)->dict:
  # Shopify session token is HS256 with your API secret and audience=API key
  return jwt.decode(
    token,
    settings.SHOPIFY_API_SECRET,
    algorithms=["HS256"],
    audience=settings.SHOPIFY_API_KEY,
    options={"require":["exp","iss","dest","aud","sub"]}
  )

def shopify_get(shop_domain: str, access_token: str, path: str, params: Optional[dict] = None) -> dict:
    url = f"https://{shop_domain}/admin/api/2024-07/{path.lstrip('/')}"
    r = requests.get(url, headers={"X-Shopify-Access-Token": access_token}, params=params or {}, timeout=30)

    if r.status_code >= 400:
        try:
            detail = r.json()
        except Exception:
            detail = {"raw": r.text}

        # ✅ return a nicer exception message
        msg = detail.get("errors") if isinstance(detail, dict) else detail
        raise Exception(f"Shopify API blocked this request ({r.status_code}): {msg}")

    return r.json()
