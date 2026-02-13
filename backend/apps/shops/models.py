from django.db import models

class Shop(models.Model):
  created_at=models.DateTimeField(auto_now_add=True)
  updated_at=models.DateTimeField(auto_now=True)
  shop_domain=models.CharField(max_length=255, unique=True)
  access_token=models.TextField()
  scopes=models.TextField(blank=True)
  installed_at=models.DateTimeField(auto_now_add=True)
  last_synced_at=models.DateTimeField(null=True, blank=True)

  def __str__(self): return self.shop_domain
