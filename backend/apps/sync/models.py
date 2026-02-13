from django.db import models
from apps.shops.models import Shop

class OrderSnapshot(models.Model):
  shop=models.ForeignKey(Shop, on_delete=models.CASCADE)
  order_id=models.BigIntegerField()
  created_at=models.DateTimeField()
  processed_at=models.DateTimeField(null=True, blank=True)
  total_price=models.DecimalField(max_digits=12, decimal_places=2, default=0)
  currency=models.CharField(max_length=10, blank=True)
  financial_status=models.CharField(max_length=50, blank=True)
  fulfillment_status=models.CharField(max_length=50, blank=True)
  country=models.CharField(max_length=5, blank=True)
  has_tracking=models.BooleanField(default=False)
  raw=models.JSONField(default=dict)

  class Meta:
    unique_together=("shop","order_id")

class RefundEvent(models.Model):
  shop=models.ForeignKey(Shop, on_delete=models.CASCADE)
  order=models.ForeignKey(OrderSnapshot, on_delete=models.CASCADE, related_name="refunds")
  refund_id=models.BigIntegerField()
  created_at=models.DateTimeField()
  amount=models.DecimalField(max_digits=12, decimal_places=2, default=0)
  raw=models.JSONField(default=dict)

  class Meta:
    unique_together=("shop","refund_id")
