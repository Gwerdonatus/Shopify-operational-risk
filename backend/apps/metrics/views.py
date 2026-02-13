from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .engine import compute_metrics
from .models import MetricSnapshot

@require_GET
def me(request):
  shop=getattr(request,"shop",None)
  payload=getattr(request,"shopify_payload",{}) or {}
  return JsonResponse({"shop": shop.shop_domain if shop else None, "dest": payload.get("dest"), "sub": payload.get("sub")})

@require_GET
def latest_metrics(request):
  shop=getattr(request,"shop",None)
  if not shop:
    return JsonResponse({"detail":"Not installed"}, status=403)

  data = compute_metrics(shop)
  MetricSnapshot.objects.create(shop=shop, payload=data)
  return JsonResponse({"shop": shop.shop_domain, **data})
