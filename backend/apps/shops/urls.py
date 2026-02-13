from django.urls import path
from .views import install, callback, dev_session_token, debug_shop

urlpatterns = [
  path("install", install),
  path("callback", callback),
  path("dev-session", dev_session_token),
  path("debug-shop", debug_shop),
]
