from django.contrib import admin
from .models import Shop
@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
  list_display=("shop_domain","installed_at","last_synced_at","updated_at")
  search_fields=("shop_domain",)
  readonly_fields=("installed_at","created_at","updated_at","last_synced_at")
