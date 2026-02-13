from django.contrib import admin
from .models import MetricSnapshot
@admin.register(MetricSnapshot)
class MetricSnapshotAdmin(admin.ModelAdmin):
  list_display=("shop","computed_at")
  list_filter=("shop","computed_at")
