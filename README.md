# Payout Health — Full MVP (Phase 1 + Phase 2 + minimal sync + metrics)

This is a single repo you can keep using without regenerating zips.

## What works in this MVP
✅ Landing + waitlist (Next.js)  
✅ Shopify OAuth install + callback (Django)  
✅ Embedded app (Next.js + Polaris + App Bridge)  
✅ Session token auth to Django endpoints  
✅ One-click sync (orders + refunds last 60 days)  
✅ Metrics (refund velocity, tracking coverage, country concentration)  

> Notes: This does NOT yet do real payout prediction or disputes (Phase 3+). It's the fastest “working MVP”.

---

## Step-by-step setup (Windows, free)

### A) Install prerequisites
1) Python 3.10+  
2) Node.js 18+  
3) Cloudflared (Cloudflare Tunnel)

### B) Backend setup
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

### C) Frontend setup
```bat
cd ..\frontend
copy .env.example .env.local
npm install
npm run dev
```

---

## Cloudflare tunnels (free)

You need TWO tunnels so Shopify can:
- reach backend callback URL
- open the embedded app URL

### 1) Tunnel backend (port 8000)
```bat
cloudflared tunnel --url http://localhost:8000
```
Copy the `https://...trycloudflare.com` URL and set in `backend/.env`:
- `BACKEND_PUBLIC_URL=...`
Also add it to:
- `DJANGO_ALLOWED_HOSTS` (comma-separated)

### 2) Tunnel frontend (port 3000)
```bat
cloudflared tunnel --url http://localhost:3000
```
Copy URL and set in `backend/.env`:
- `FRONTEND_PUBLIC_URL=...`

Set in `frontend/.env.local`:
- `NEXT_PUBLIC_API_BASE_URL=<BACKEND_PUBLIC_URL>`
- `NEXT_PUBLIC_SHOPIFY_API_KEY=<SHOPIFY_API_KEY>`

---

## Shopify Partner dashboard settings

Create an app in Shopify Partners.

Set:
- **App URL**: `<FRONTEND_PUBLIC_URL>`
- **Allowed redirection URL(s)**: `<BACKEND_PUBLIC_URL>/shopify/callback`

In `backend/.env` set:
- `SHOPIFY_API_KEY=...`
- `SHOPIFY_API_SECRET=...`

---

## Install on a dev store

Open:
`<BACKEND_PUBLIC_URL>/shopify/install?shop=yourstore.myshopify.com`

After install, it redirects to:
`<FRONTEND_PUBLIC_URL>/embedded?shop=...`

Open it from inside Shopify Admin so it includes `host` in the URL.

---

## Using the MVP
Inside the embedded app:
1) Click **Sync last 60 days**
2) Dashboard updates with metrics + risk score

---

## If you hit an error
Paste the full error + the URL you’re on, and I’ll tell you exactly what to change.
