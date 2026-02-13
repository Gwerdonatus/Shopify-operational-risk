from django.contrib import admin
from .models import Lead
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
  list_display=("created_at","email","store_url","revenue_band","primary_concern")
  search_fields=("email","store_url","message")
  list_filter=("revenue_band","primary_concern","created_at")
  readonly_fields=("created_at","updated_at","ip_address","user_agent")
