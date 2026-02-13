import base64, hashlib, hmac
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def _verify(request)->bool:
  h=request.META.get("HTTP_X_SHOPIFY_HMAC_SHA256","")
  digest=hmac.new(settings.SHOPIFY_API_SECRET.encode("utf-8"), request.body, hashlib.sha256).digest()
  computed=base64.b64encode(digest).decode()
  return hmac.compare_digest(computed, h)

@csrf_exempt
def orders_create(request):
  if request.method!="POST": return JsonResponse({"detail":"method not allowed"}, status=405)
  if settings.SHOPIFY_API_SECRET and not _verify(request): return JsonResponse({"detail":"invalid webhook"}, status=401)
  return JsonResponse({"ok": True})

@csrf_exempt
def refunds_create(request):
  if request.method!="POST": return JsonResponse({"detail":"method not allowed"}, status=405)
  if settings.SHOPIFY_API_SECRET and not _verify(request): return JsonResponse({"detail":"invalid webhook"}, status=401)
  return JsonResponse({"ok": True})
