# eSales FastAPI Backend

This is a ready-to-run scaffold generated from DOCUMENT.md for a multi-tenant Inventory and Sales Management system.

Quickstart:
- Copy .env.example to .env and adjust values if needed
- docker compose up --build
- Open http://localhost:8000/docs

Includes:
- FastAPI + SQLAlchemy (async) + PostgreSQL
- Redis + Celery (worker + beat)
- RBAC (roles/permissions) per tenant
- Idempotency keys for critical endpoints
- Audit logging hooks
- Unit tests (pytest)
