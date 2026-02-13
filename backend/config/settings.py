import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------------------
# Core
# ------------------------------------------------------------------------------
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-secret-key-change-me")
DEBUG = os.getenv("DJANGO_DEBUG", "1") == "1"

# Robust ALLOWED_HOSTS parsing (removes spaces, empty items)
_raw_hosts = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1")
ALLOWED_HOSTS = [h.strip() for h in _raw_hosts.split(",") if h.strip()]

# OPTIONAL DEV SAFETY NET:
# If you *still* get DisallowedHost during local tunneling,
# uncomment next line temporarily (do not keep for production):
# if DEBUG: ALLOWED_HOSTS = ["*"]

# ------------------------------------------------------------------------------
# Apps
# ------------------------------------------------------------------------------
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "corsheaders",
    "apps.leads",
    "apps.shops",
    "apps.metrics",
    "apps.webhooks",
    "apps.sync",
]

# ------------------------------------------------------------------------------
# Middleware
# ------------------------------------------------------------------------------
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.shops.auth.ShopifySessionAuthMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]

WSGI_APPLICATION = "config.wsgi.application"

# ------------------------------------------------------------------------------
# Database
# ------------------------------------------------------------------------------
DB_ENGINE = os.getenv("DB_ENGINE", "sqlite").lower()

if DB_ENGINE == "postgres":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("POSTGRES_DB", "payouthealth"),
            "USER": os.getenv("POSTGRES_USER", "payouthealth"),
            "PASSWORD": os.getenv("POSTGRES_PASSWORD", "payouthealth"),
            "HOST": os.getenv("POSTGRES_HOST", "localhost"),
            "PORT": os.getenv("POSTGRES_PORT", "5432"),
        }
    }
else:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}

# ------------------------------------------------------------------------------
# Locale / Static
# ------------------------------------------------------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = os.getenv("DJANGO_TIME_ZONE", "UTC")
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ------------------------------------------------------------------------------
# CORS
# ------------------------------------------------------------------------------
_raw_cors = os.getenv("CORS_ALLOWED_ORIGINS", "http://localhost:3000")
CORS_ALLOWED_ORIGINS = [o.strip() for o in _raw_cors.split(",") if o.strip()]

# ------------------------------------------------------------------------------
# DRF
# ------------------------------------------------------------------------------
REST_FRAMEWORK = {"DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"]}

# ------------------------------------------------------------------------------
# Shopify settings
# ------------------------------------------------------------------------------
SHOPIFY_API_KEY = os.getenv("SHOPIFY_API_KEY", "")
SHOPIFY_API_SECRET = os.getenv("SHOPIFY_API_SECRET", "")

_raw_scopes = os.getenv("SHOPIFY_SCOPES", "read_orders,read_fulfillments")
SHOPIFY_SCOPES = [s.strip() for s in _raw_scopes.split(",") if s.strip()]

# Public URLs (Cloudflare tunnels)
BACKEND_PUBLIC_URL = os.getenv("BACKEND_PUBLIC_URL", "")
FRONTEND_PUBLIC_URL = os.getenv("FRONTEND_PUBLIC_URL", "")

LEAD_SUBMIT_COOLDOWN_SECONDS = int(os.getenv("LEAD_SUBMIT_COOLDOWN_SECONDS", "30"))

# ------------------------------------------------------------------------------
# Security headers for embedded apps (safe defaults for dev)
# ------------------------------------------------------------------------------
X_FRAME_OPTIONS = "ALLOWALL"
CSRF_TRUSTED_ORIGINS = [
    "http://localhost:3000",
] + ([BACKEND_PUBLIC_URL] if BACKEND_PUBLIC_URL else []) + ([FRONTEND_PUBLIC_URL] if FRONTEND_PUBLIC_URL else [])
CSRF_TRUSTED_ORIGINS = [u for u in CSRF_TRUSTED_ORIGINS if u.startswith("http")]
