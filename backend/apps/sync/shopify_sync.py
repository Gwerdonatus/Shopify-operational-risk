from __future__ import annotations
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Tuple, List

from django.utils import timezone as dj_tz
from apps.shops.shopify import shopify_get
from apps.shops.models import Shop
from .models import OrderSnapshot, RefundEvent

def _parse_dt(s: str):
  if not s: return None
  # Shopify returns ISO8601 with timezone
  return datetime.fromisoformat(s.replace("Z","+00:00"))

def sync_last_60_days(shop: Shop) -> Tuple[int,int]:
  """Fetch last ~60 days of orders (paid/any) and extract refund events.

  MVP simplification:
  - Pull orders via REST Admin API
  - Store snapshots + refund events
  """
  since = (dj_tz.now() - timedelta(days=60)).astimezone(timezone.utc).isoformat()
  page = 1
  created_orders = 0
  created_refunds = 0

  # Shopify REST pagination uses Link headers; for MVP we use status=any + limit and stop after a few pages.
  # This keeps it simple; later you can implement cursor pagination.
  params = {
    "status":"any",
    "limit": 250,
    "created_at_min": since,
    "fields": "id,created_at,processed_at,total_price,currency,financial_status,fulfillment_status,shipping_address,fulfillments,refunds,line_items",
  }

  data = shopify_get(shop.shop_domain, shop.access_token, "orders.json", params=params)
  orders = data.get("orders", [])

  for o in orders:
    order_id = int(o["id"])
    shipping = o.get("shipping_address") or {}
    country = (shipping.get("country_code") or shipping.get("country") or "")[:5]
    fulfillments = o.get("fulfillments") or []
    has_tracking = any(bool(f.get("tracking_number") or f.get("tracking_numbers")) for f in fulfillments)

    obj, created = OrderSnapshot.objects.update_or_create(
      shop=shop, order_id=order_id,
      defaults={
        "created_at": _parse_dt(o.get("created_at")),
        "processed_at": _parse_dt(o.get("processed_at")),
        "total_price": Decimal(str(o.get("total_price") or "0")),
        "currency": o.get("currency") or "",
        "financial_status": o.get("financial_status") or "",
        "fulfillment_status": o.get("fulfillment_status") or "",
        "country": country,
        "has_tracking": has_tracking,
        "raw": o,
      }
    )
    if created:
      created_orders += 1

    for r in (o.get("refunds") or []):
      refund_id = int(r["id"])
      # compute amount from transactions if present
      amt = Decimal("0")
      for tx in (r.get("transactions") or []):
        if tx.get("kind") == "refund":
          amt += Decimal(str(tx.get("amount") or "0"))
      ro, rcreated = RefundEvent.objects.update_or_create(
        shop=shop, refund_id=refund_id,
        defaults={
          "order": obj,
          "created_at": _parse_dt(r.get("created_at")),
          "amount": amt,
          "raw": r,
        }
      )
      if rcreated:
        created_refunds += 1

  shop.last_synced_at = dj_tz.now()
  shop.save(update_fields=["last_synced_at"])
  return created_orders, created_refunds
