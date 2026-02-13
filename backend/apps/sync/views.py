from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt  # ✅ add
from .shopify_sync import sync_last_60_days

@csrf_exempt  # ✅ add
@require_POST
@require_POST
def start_sync(request):
    shop = getattr(request, "shop", None)
    if not shop:
        return JsonResponse({"detail": "Not installed"}, status=403)

    try:
        created_orders, created_refunds = sync_last_60_days(shop)
        return JsonResponse({"ok": True, "created_orders": created_orders, "created_refunds": created_refunds, "last_synced_at": shop.last_synced_at})
    except Exception as e:
        return JsonResponse({"detail": str(e)}, status=400)

