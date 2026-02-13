from django.db import models
from apps.shops.models import Shop

class MetricSnapshot(models.Model):
  shop=models.ForeignKey(Shop, on_delete=models.CASCADE)
  computed_at=models.DateTimeField(auto_now_add=True)
  payload=models.JSONField(default=dict)
