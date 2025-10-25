# BlockPulse — Web3 Backend (Phase 1)

FastAPI + Web3.py backend providing secure APIs for wallet creation, transaction broadcast, basic event listening, and health checks.

## Quick Start

```bash
# 1) Configure environment
cp .env.example .env

# 2) Run locally
docker compose up --build
# or
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API (MVP)
- `POST /auth/token` → exchange API key for short-lived JWT
- `POST /wallet/new` → create a wallet; returns address + encrypted keystore (no raw private key)
- `POST /tx/send` → broadcast a signed transaction (hex)
- `GET  /events/status` → basic listener status
- `GET  /healthz` → health check
```

## Security
- All endpoints (except `/healthz` and `/auth/token`) require `Authorization: Bearer <JWT>`
- Set strong `API_KEY` in `.env` for token issuance
- Never log secrets; keystores are returned to caller only
```