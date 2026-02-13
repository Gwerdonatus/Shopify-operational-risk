from django.urls import path
from .views import orders_create, refunds_create
urlpatterns=[path('orders/create',orders_create), path('refunds/create',refunds_create)]
