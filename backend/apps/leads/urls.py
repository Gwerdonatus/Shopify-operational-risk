from django.urls import path
from .views import create_lead, list_leads
urlpatterns=[path('leads/',create_lead), path('admin/leads/',list_leads)]
