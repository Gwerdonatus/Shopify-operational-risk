from __future__ import annotations
from datetime import timedelta
from django.utils import timezone
from django.db.models import Count, Sum
from apps.sync.models import OrderSnapshot, RefundEvent

def compute_metrics(shop):
  now = timezone.now()
  since7 = now - timedelta(days=7)
  since60 = now - timedelta(days=60)

  orders7 = OrderSnapshot.objects.filter(shop=shop, created_at__gte=since7)
  orders60 = OrderSnapshot.objects.filter(shop=shop, created_at__gte=since60)

  total_orders_7 = orders7.count()
  total_orders_60 = orders60.count()

  refunds7 = RefundEvent.objects.filter(shop=shop, created_at__gte=since7)
  refund_count_7 = refunds7.count()

  refund_rate_7 = (refund_count_7 / total_orders_7) if total_orders_7 else 0.0

  # fulfillment delay proxy: paid orders without tracking (last 7d)
  no_tracking_7 = orders7.filter(has_tracking=False).count()
  no_tracking_rate_7 = (no_tracking_7 / total_orders_7) if total_orders_7 else 0.0

  # concentration: top country share (last 7d)
  top_country = ""
  top_country_share = 0.0
  agg = orders7.exclude(country="").values("country").annotate(c=Count("id")).order_by("-c")
  if agg:
    top_country = agg[0]["country"]
    top_country_share = agg[0]["c"] / total_orders_7 if total_orders_7 else 0.0

  # simple risk score
  score = 0
  reasons = []
  if refund_rate_7 >= 0.05:
    score += 2; reasons.append("Refund rate elevated (7d).")
  if no_tracking_rate_7 >= 0.25:
    score += 2; reasons.append("Tracking coverage low (7d).")
  if top_country_share >= 0.6 and total_orders_7 >= 10:
    score += 1; reasons.append("Country concentration risk (7d).")

  if score <= 1:
    risk = "low"
    confidence = "high"
  elif score <= 3:
    risk = "medium"
    confidence = "medium"
  else:
    risk = "high"
    confidence = "low"

  return {
    "window": {"since_7d": since7.isoformat(), "since_60d": since60.isoformat()},
    "counts": {"orders_7d": total_orders_7, "orders_60d": total_orders_60, "refunds_7d": refund_count_7},
    "rates": {"refund_rate_7d": round(refund_rate_7, 4), "no_tracking_rate_7d": round(no_tracking_rate_7, 4)},
    "concentration": {"top_country": top_country, "top_country_share_7d": round(top_country_share, 4)},
    "risk": {"risk_score": risk, "payout_confidence": confidence, "reasons": reasons},
    "highlights": [
      {"title": "Refund rate (7d)", "detail": f"{round(refund_rate_7*100,2)}%"},
      {"title": "Tracking missing (7d)", "detail": f"{round(no_tracking_rate_7*100,2)}%"},
      {"title": "Top country share (7d)", "detail": f"{top_country} {round(top_country_share*100,2)}%"},
    ],
  }
