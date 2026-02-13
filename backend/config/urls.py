from django.contrib import admin
from django.urls import path, include
from apps.leads.views import healthz

urlpatterns = [
  path("admin/", admin.site.urls),
  path("healthz/", healthz),
  path("api/", include("apps.leads.urls")),
  path("api/", include("apps.metrics.urls")),
  path("api/", include("apps.sync.urls")),
  path("shopify/", include("apps.shops.urls")),
  path("webhooks/", include("apps.webhooks.urls")),
]
