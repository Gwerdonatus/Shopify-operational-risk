from django.db import models

REVENUE_BANDS=[("lt_10k","< $10k/mo"),("10_50k","$10k–$50k/mo"),("50_150k","$50k–$150k/mo"),("150_500k","$150k–$500k/mo"),("500k_plus","$500k+/mo")]
CONCERNS=[("payouts","Payout holds / missing payouts"),("refunds","Refund spikes"),("disputes","Chargebacks / disputes"),("fulfillment","Fulfillment delays / tracking issues"),("other","Other")]

class Lead(models.Model):
  created_at=models.DateTimeField(auto_now_add=True)
  updated_at=models.DateTimeField(auto_now=True)
  email=models.EmailField()
  store_url=models.CharField(max_length=255, blank=True)
  revenue_band=models.CharField(max_length=20, choices=REVENUE_BANDS, default="10_50k")
  primary_concern=models.CharField(max_length=20, choices=CONCERNS, default="payouts")
  message=models.TextField(blank=True)
  ip_address=models.GenericIPAddressField(null=True, blank=True)
  user_agent=models.CharField(max_length=300, blank=True)
  def __str__(self): return f"{self.email} ({self.revenue_band})"
