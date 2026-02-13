from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from .models import Shop
from .shopify import verify_session_token

class ShopifySessionAuthMiddleware(MiddlewareMixin):
  def process_request(self, request):
    if not request.path.startswith("/api/app/"):
      return None
    auth=request.META.get("HTTP_AUTHORIZATION","")
    if not auth.startswith("Bearer "):
      return JsonResponse({"detail":"Missing session token"}, status=401)
    token=auth.split(" ",1)[1].strip()
    try:
      payload=verify_session_token(token)
    except Exception:
      return JsonResponse({"detail":"Invalid session token"}, status=401)
    shop_domain=(payload.get("dest") or "").replace("https://","").replace("http://","")
    if not shop_domain:
      return JsonResponse({"detail":"Invalid token dest"}, status=401)
    shop=Shop.objects.filter(shop_domain=shop_domain).first()
    if not shop:
      return JsonResponse({"detail":"Shop not installed"}, status=403)
    request.shop=shop
    request.shopify_payload=payload
    return None
