from fastapi import APIRouter, Depends, Security
from fastapi.security import HTTPBearer
from app.api.v1 import (
    tenants, users, roles, permissions, items, warehouses, invoices, payments, receipts,
    tax_codes, auth, api_credentials, einvoice_credentials, parties, payment_methods,
    invoice_payments, sales_receipt_invoices, role_permissions, tenant_users,
    withholdings, credit_notes, debit_notes, returns, activity_logs,
    orders, pos_terminals, pos_shifts, reports, extra, companies
)
from app.api.deps import get_current_user

api_router = APIRouter()

# Public routes
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])

# Security scheme for protected routes - enables Authorize button in Swagger UI
http_bearer = HTTPBearer(auto_error=False)

# Protected routes: require bearer token via get_current_user
# Adding HTTPBearer as dependency enables Swagger UI to send the token
protected = [Security(http_bearer), Depends(get_current_user)]

api_router.include_router(tenants.router, prefix="/tenants", tags=["tenants"], dependencies=protected)
api_router.include_router(users.router, prefix="/users", tags=["users"], dependencies=protected)
api_router.include_router(roles.router, prefix="/roles", tags=["roles"], dependencies=protected)
api_router.include_router(permissions.router, prefix="/permissions", tags=["permissions"], dependencies=protected)
api_router.include_router(companies.router, prefix="/companies", tags=["companies"], dependencies=protected)
api_router.include_router(items.router, prefix="/items", tags=["items"], dependencies=protected)
api_router.include_router(warehouses.router, prefix="/warehouses", tags=["warehouses"], dependencies=protected)
api_router.include_router(invoices.router, prefix="/invoices", tags=["invoices"], dependencies=protected)
api_router.include_router(payments.router, prefix="/payments", tags=["payments"], dependencies=protected)
api_router.include_router(receipts.router, prefix="/receipts", tags=["receipts"], dependencies=protected)
api_router.include_router(tax_codes.router, prefix="/tax-codes", tags=["tax-codes"], dependencies=protected)
api_router.include_router(api_credentials.router, prefix="/api-credentials", tags=["api-credentials"], dependencies=protected)
api_router.include_router(einvoice_credentials.router, prefix="/einvoice-credentials", tags=["einvoice-credentials"], dependencies=protected)
api_router.include_router(parties.router, prefix="/parties", tags=["parties"], dependencies=protected)
api_router.include_router(payment_methods.router, prefix="/payment-methods", tags=["payment-methods"], dependencies=protected)
api_router.include_router(invoice_payments.router, prefix="/invoice-payments", tags=["invoice-payments"], dependencies=protected)
api_router.include_router(sales_receipt_invoices.router, prefix="/sales-receipt-invoices", tags=["sales-receipt-invoices"], dependencies=protected)
api_router.include_router(role_permissions.router, prefix="/role-permissions", tags=["role-permissions"], dependencies=protected)
api_router.include_router(tenant_users.router, prefix="/tenant-users", tags=["tenant-users"], dependencies=protected)
api_router.include_router(withholdings.router, prefix="/withholdings", tags=["withholdings"], dependencies=protected)
api_router.include_router(credit_notes.router, prefix="/credit-notes", tags=["credit-notes"], dependencies=protected)
api_router.include_router(debit_notes.router, prefix="/debit-notes", tags=["debit-notes"], dependencies=protected)
api_router.include_router(returns.router, prefix="/returns", tags=["returns"], dependencies=protected)
api_router.include_router(activity_logs.router, prefix="/activity-logs", tags=["activity-logs"], dependencies=protected)

# New POS, Orders and Reports endpoints
api_router.include_router(orders.router, prefix="/orders", tags=["orders"], dependencies=protected)
api_router.include_router(pos_terminals.router, prefix="/pos-terminals", tags=["pos-terminals"], dependencies=protected)
api_router.include_router(pos_shifts.router, prefix="/pos-shifts", tags=["pos-shifts"], dependencies=protected)
api_router.include_router(reports.router, prefix="/reports", tags=["reports"], dependencies=protected)
api_router.include_router(extra.router, prefix="/extra", tags=["extra"], dependencies=protected)
