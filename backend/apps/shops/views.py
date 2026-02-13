import secrets
from django.conf import settings
from django.http import JsonResponse, HttpResponseRedirect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

from .models import Shop
from .shopify import build_oauth_url, exchange_code_for_token, verify_hmac
from .dev_session import make_dev_session_token


def _clean(shop: str) -> str:
    return (shop or "").strip().lower().replace("https://", "").replace("http://", "")


@api_view(["GET"])
@permission_classes([AllowAny])
def install(request):
    shop = _clean(request.GET.get("shop", ""))
    if not shop or ".myshopify.com" not in shop:
        return JsonResponse({"detail": "Missing/invalid shop"}, status=400)
    if not settings.BACKEND_PUBLIC_URL:
        return JsonResponse({"detail": "BACKEND_PUBLIC_URL not set in .env"}, status=500)

    state = secrets.token_urlsafe(16)
    request.session["oauth_state"] = state
    redirect_uri = f"{settings.BACKEND_PUBLIC_URL}/shopify/callback"
    scopes = ",".join(settings.SHOPIFY_SCOPES)
    return HttpResponseRedirect(build_oauth_url(shop, redirect_uri, state, scopes))


@api_view(["GET"])
@permission_classes([AllowAny])
def callback(request):
    params = request.GET.dict()
    if not verify_hmac(params, settings.SHOPIFY_API_SECRET):
        return JsonResponse({"detail": "HMAC verification failed"}, status=400)

    shop = _clean(params.get("shop", ""))
    code = params.get("code", "")
    state = params.get("state", "")
    if not shop or not code:
        return JsonResponse({"detail": "Missing shop/code"}, status=400)

    if request.session.get("oauth_state") != state:
        return JsonResponse({"detail": "Invalid OAuth state"}, status=400)

    token = exchange_code_for_token(shop, code)
    scopes = params.get("scope", "")

    Shop.objects.update_or_create(
        shop_domain=shop,
        defaults={"access_token": token, "scopes": scopes},
    )

    if not settings.FRONTEND_PUBLIC_URL:
        return JsonResponse({"ok": True, "shop": shop, "next": f"/embedded?shop={shop}"})

    return HttpResponseRedirect(f"{settings.FRONTEND_PUBLIC_URL}/embedded?shop={shop}")


@api_view(["GET"])
@permission_classes([AllowAny])
def dev_session_token(request):
    """
    DEV ONLY: Generates a Shopify-like session token (JWT) for an installed shop.
    Only available when DEBUG=1.
    """
    if not settings.DEBUG:
        return JsonResponse({"detail": "Not available"}, status=404)

    shop = _clean(request.GET.get("shop", ""))
    if not shop:
        return JsonResponse({"detail": "Missing shop query param"}, status=400)

    s = Shop.objects.filter(shop_domain=shop).first()
    if not s:
        return JsonResponse({"detail": "Shop not installed yet. Install first."}, status=404)

    if not settings.SHOPIFY_API_KEY or not settings.SHOPIFY_API_SECRET:
        return JsonResponse({"detail": "Missing SHOPIFY_API_KEY/SHOPIFY_API_SECRET in .env"}, status=500)

    token = make_dev_session_token(shop)
    return JsonResponse({"ok": True, "shop": shop, "token": token})


@api_view(["GET"])
@permission_classes([AllowAny])
def debug_shop(request):
    shop = _clean(request.GET.get("shop", ""))
    s = Shop.objects.filter(shop_domain=shop).first()
    if not s:
        return JsonResponse({"detail": "Not installed"}, status=404)
    return JsonResponse({"shop": s.shop_domain, "scopes": s.scopes, "token_prefix": s.access_token[:10]})
