# Backend (Django/DRF) — Full MVP

Includes:
- Waitlist leads API
- Shopify OAuth install/callback
- Session-token protected app endpoints
- Minimal sync (orders + refunds last 60 days)
- Metrics endpoint (refund velocity, tracking coverage, concentration)

## Run locally (Windows)

```bat
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8000
```

Health check: `http://localhost:8000/healthz/`
Admin: `http://localhost:8000/admin/`

## Shopify install URL (after tunneling backend)
`{BACKEND_PUBLIC_URL}/shopify/install?shop=yourstore.myshopify.com`

## API endpoints (embedded app)
- `POST /api/app/sync/start`
- `GET /api/app/metrics/latest`
- `GET /api/app/me`

All require:
`Authorization: Bearer <Shopify session token>`
