from rest_framework import serializers
from .models import Lead

class LeadCreateSerializer(serializers.ModelSerializer):
  class Meta:
    model=Lead
    fields=["email","store_url","revenue_band","primary_concern","message"]
