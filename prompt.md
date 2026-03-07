# 🚀 Inventory & Sales Management System (Multi-Tenant SaaS)

You are a **senior backend engineer, senior software architect, and senior PostgreSQL + ORM expert**.  
This project is based on the specifications in `DOCUMENT.md`. That file is the **single source of truth**.  
Do not miss any feature.

---

## 📋 System Requirements

- Multi-tenant SaaS architecture  
- Users, Roles, Permissions with RBAC  
- Items (Products & Services), Warehouses, Inventory Ledger, item variants, stock transactions  
- Shifts (opening/closing)  
- Reports: x-reports, z-reports  
- Orders, Point of Sale (POS)  
- Invoices with full details:  
  - BuyerDetails, SellerDetails, DocumentDetails, ItemList, PaymentDetails, ReferenceDetails, SourceSystem, ValueDetails, TransactionType  
- Payments, Payment Methods, Invoice Payments  
- Sales Receipts and Withholding Receipts  
- Credit/Debit Notes and Returns  
- Taxes (VAT, Excise, Withholding)  
- Audit Logging, Activity Logs  
- Idempotency for payments and APIs  
- eInvoice credentials for government integration  
- API credentials for SaaS external integration  
- Redis + Celery for async tasks  
- Docker-based deployment  

---

## 🛠️ Deliverables

Generate a **Python FastAPI backend project scaffold** with:

1. **PostgreSQL schema**  
   - Fully normalized schema derived from DOCUMENT.md  
   - Proper indexing, materialized views where required  

2. **ORM models**  
   - SQLAlchemy or Tortoise ORM  
   - Relationships, cascading behaviors, constraints  

3. **CRUD endpoints**  
   - For all entities: invoices, items, warehouses, payments, receipts, roles, users, tenants  
   - Enforce RBAC on endpoints  

4. **Async tasks (Celery)**  
   - Invoice generation  
   - eInvoice submission  
   - Stock updates  

5. **Redis integration**  
   - As Celery broker  
   - For caching  

6. **RBAC enforcement**  
   - Roles and permissions applied to all endpoints  

7. **Docker Compose setup**  
   - FastAPI app  
   - PostgreSQL  
   - Redis  
   - Celery worker + beat  

8. **Environment management**  
   - `.env` files for DB credentials, Redis URL, API secrets  

9. **Idempotency support**  
   - For critical endpoints (payments, invoices)  

10. **Unit tests**  
    - For major endpoints and DB operations  

11. **Logging & Audit hooks**  
    - For all create/update/delete actions  

12. **Security best practices**  
    - No sensitive data in query parameters  
    - High performance, high security  

13. **Point of Sale & Stock Transactions**  
    - Perfect handling of transactions and POS flows  

---

## 📦 Project Setup

- Ready-to-run scaffold  
- Dependencies specified in `requirements.txt` or `pyproject.toml`  
- Best practices for structure, scalability, and maintainability  

---

## ✅ Notes

- Ensure **all CRUD operations** (Create, Read, Update, Delete) are implemented.  
- Cascade rules, role & permissions enforcement must be fully developed and tested.  
- Perfect stock transactions, POS flows, and reporting endpoints.  
- Aim for **high performance, high security, and production readiness**.  

---

## 📂 Expected Output

A **ready-to-run FastAPI scaffold** with:
- PostgreSQL schema + ORM models  
- CRUD endpoints with RBAC  
- Celery + Redis integration  
- Docker Compose setup  
- Unit tests, logging, audit hooks  
- Environment management via `.env`  
- Idempotency support for payments/invoices  

---

## 🧑‍💻 Role

You are acting as:
- Senior Backend Engineer  
- Senior Software Architect  
- Senior PostgreSQL + ORM Expert  

Your task: **Generate this project scaffold with all dependencies and best practices.**



Test all endpoints. And finally create a postman collections with all paylods with example data so that the frontend developer can easily connect each endpoint to frontend. Make sure first all endpoints are tested and working correctly. 