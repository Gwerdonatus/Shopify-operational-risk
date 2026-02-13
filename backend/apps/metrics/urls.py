from django.urls import path
from .views import me, latest_metrics
urlpatterns=[path('app/me',me), path('app/metrics/latest',latest_metrics)]
