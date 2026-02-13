from django.urls import path
from .views import start_sync

urlpatterns = [
  path("app/sync/start", start_sync, name="start_sync"),
]
