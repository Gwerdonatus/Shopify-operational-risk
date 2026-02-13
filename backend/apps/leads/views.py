from datetime import timedelta
from django.conf import settings
from django.utils import timezone
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from .models import Lead
from .serializers import LeadCreateSerializer

@api_view(["GET"])
@permission_classes([AllowAny])
def healthz(request):
  return JsonResponse({"ok": True})

def _ip(request):
  xff=request.META.get("HTTP_X_FORWARDED_FOR")
  if xff: return xff.split(",")[0].strip()
  return request.META.get("REMOTE_ADDR")

@api_view(["POST"])
@permission_classes([AllowAny])
def create_lead(request):
  ip=_ip(request)
  cooldown=getattr(settings,"LEAD_SUBMIT_COOLDOWN_SECONDS",30)
  if ip and Lead.objects.filter(ip_address=ip, created_at__gte=timezone.now()-timedelta(seconds=cooldown)).exists():
    return Response({"detail":"Please wait a moment before submitting again."}, status=status.HTTP_429_TOO_MANY_REQUESTS)
  s=LeadCreateSerializer(data=request.data); s.is_valid(raise_exception=True)
  ua=request.META.get("HTTP_USER_AGENT","")[:300]
  lead=Lead.objects.create(**s.validated_data, ip_address=ip, user_agent=ua)
  return Response({"ok": True, "lead_id": lead.id}, status=status.HTTP_201_CREATED)

@api_view(["GET"])
@permission_classes([IsAdminUser])
def list_leads(request):
  qs=Lead.objects.order_by("-created_at")[:500]
  return Response([{"id":l.id,"created_at":l.created_at,"email":l.email,"store_url":l.store_url,"revenue_band":l.revenue_band,"primary_concern":l.primary_concern,"message":l.message} for l in qs])
