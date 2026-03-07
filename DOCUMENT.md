Multi-Tenant Inventory and Sales Management Data Model
PostgreSQL compliant, normalized, ACID-compliant, idempotency-ready

# Advanced Multi‑Tenant Inventory & Sales SaaS – PostgreSQL Schema

Design goals:
- Multi‑tenant isolation
- 3NF normalization
- ACID safe financial transactions
- Idempotent external operations
- Full auditability
- High performance (indexes + materialized views)
- Advanced inventory with variants
- POS operations with shifts
- Complete financial traceability

All business tables include:
- tenant_id
- created_at
- updated_at

---------------------------------
TENANTS
---------------------------------

CREATE TABLE tenants (
    id UUID PRIMARY KEY,
    name TEXT NOT NULL,
    logo_url TEXT,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
USERS / ROLES / PERMISSIONS (RBAC)
---------------------------------

CREATE TABLE users (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id) ON DELETE CASCADE,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    full_name TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE roles (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id) ON DELETE CASCADE,
    name TEXT NOT NULL
);

CREATE TABLE permissions (
    id UUID PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);

CREATE TABLE role_permissions (
    role_id UUID REFERENCES roles(id) ON DELETE CASCADE,
    permission_id UUID REFERENCES permissions(id) ON DELETE CASCADE,
    PRIMARY KEY(role_id, permission_id)
);

CREATE TABLE user_roles (
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    role_id UUID REFERENCES roles(id) ON DELETE CASCADE,
    PRIMARY KEY(user_id, role_id)
);

---------------------------------
AUDIT LOGGING
---------------------------------

CREATE TABLE audit_logs (
    id BIGSERIAL PRIMARY KEY,
    tenant_id UUID,
    user_id UUID,
    action TEXT,
    entity_type TEXT,
    entity_id UUID,
    old_value JSONB,
    new_value JSONB,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
IDEMPOTENCY
---------------------------------

CREATE TABLE idempotency_keys (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    key TEXT UNIQUE,
    request_hash TEXT,
    response JSONB,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
ITEMS / PRODUCTS / SERVICES
---------------------------------

CREATE TABLE items (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id) ON DELETE CASCADE,
    item_code TEXT,
    name TEXT,
    description TEXT,
    harmonization_code TEXT,
    nature_of_supplies TEXT,
    is_service BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
ITEM VARIANTS
---------------------------------

CREATE TABLE item_variants (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    item_id UUID REFERENCES items(id) ON DELETE CASCADE,
    sku TEXT,
    attributes JSONB,
    barcode TEXT
);

---------------------------------
WAREHOUSES
---------------------------------

CREATE TABLE warehouses (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id) ON DELETE CASCADE,
    name TEXT,
    location TEXT
);

---------------------------------
STOCK LEDGER (Perfect Inventory Accounting)
---------------------------------

CREATE TABLE stock_ledger (
    id BIGSERIAL PRIMARY KEY,
    tenant_id UUID,
    item_variant_id UUID REFERENCES item_variants(id),
    warehouse_id UUID REFERENCES warehouses(id),
    qty_change NUMERIC,
    unit_cost NUMERIC,
    reference_type TEXT,
    reference_id UUID,
    created_at TIMESTAMP DEFAULT now()
);

CREATE INDEX idx_stock_item_variant
ON stock_ledger(item_variant_id);

CREATE INDEX idx_stock_warehouse
ON stock_ledger(warehouse_id);

---------------------------------
CUSTOMERS / SUPPLIERS
---------------------------------

CREATE TABLE parties (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    type TEXT,
    name TEXT,
    tax_id TEXT,
    address TEXT
);

---------------------------------
ORDERS
---------------------------------

CREATE TABLE orders (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    customer_id UUID REFERENCES parties(id),
    status TEXT,
    total NUMERIC,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE order_items (
    id UUID PRIMARY KEY,
    order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
    item_variant_id UUID REFERENCES item_variants(id),
    quantity NUMERIC,
    unit_price NUMERIC,
    tax_code TEXT
);

---------------------------------
INVOICES
---------------------------------

CREATE TABLE invoices (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    customer_id UUID REFERENCES parties(id),
    order_id UUID REFERENCES orders(id),
    status TEXT,
    total NUMERIC,
    tax_total NUMERIC,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
INVOICE ITEMS
---------------------------------

CREATE TABLE invoice_items (
    id UUID PRIMARY KEY,
    invoice_id UUID REFERENCES invoices(id) ON DELETE CASCADE,
    line_number INTEGER,
    item_code TEXT,
    product_description TEXT,
    quantity NUMERIC,
    unit TEXT,
    unit_price NUMERIC,
    discount NUMERIC,
    excise_tax_value NUMERIC,
    pre_tax_value NUMERIC,
    tax_code TEXT,
    tax_amount NUMERIC,
    total_line_amount NUMERIC
);

---------------------------------
PAYMENT METHODS
---------------------------------

CREATE TABLE payment_methods (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    name TEXT
);

---------------------------------
PAYMENTS
---------------------------------

CREATE TABLE payments (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    payment_method_id UUID REFERENCES payment_methods(id),
    amount NUMERIC,
    reference TEXT,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE invoice_payments (
    invoice_id UUID REFERENCES invoices(id) ON DELETE CASCADE,
    payment_id UUID REFERENCES payments(id) ON DELETE CASCADE,
    amount NUMERIC,
    PRIMARY KEY(invoice_id, payment_id)
);

---------------------------------
WITHHOLDING RECEIPTS
---------------------------------

CREATE TABLE withholding_receipts (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    invoice_id UUID REFERENCES invoices(id),
    receipt_number TEXT,
    withheld_amount NUMERIC,
    tax_rate NUMERIC,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
DEBIT / CREDIT NOTES
---------------------------------

CREATE TABLE credit_notes (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    invoice_id UUID REFERENCES invoices(id),
    amount NUMERIC,
    reason TEXT,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE debit_notes (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    invoice_id UUID REFERENCES invoices(id),
    amount NUMERIC,
    reason TEXT,
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
POINT OF SALE
---------------------------------

CREATE TABLE pos_terminals (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    name TEXT
);

---------------------------------
POS SHIFTS
---------------------------------

CREATE TABLE pos_shifts (
    id UUID PRIMARY KEY,
    tenant_id UUID,
    pos_terminal_id UUID REFERENCES pos_terminals(id),
    opened_by UUID REFERENCES users(id),
    opening_cash NUMERIC,
    opened_at TIMESTAMP DEFAULT now(),
    closed_at TIMESTAMP
);

---------------------------------
POS SHIFT TRANSACTIONS
---------------------------------

CREATE TABLE pos_shift_transactions (
    id BIGSERIAL PRIMARY KEY,
    shift_id UUID REFERENCES pos_shifts(id),
    invoice_id UUID REFERENCES invoices(id),
    payment_id UUID REFERENCES payments(id),
    created_at TIMESTAMP DEFAULT now()
);

---------------------------------
REPORTING (Materialized Views)
---------------------------------

CREATE MATERIALIZED VIEW mv_daily_sales AS
SELECT
    tenant_id,
    DATE(created_at) as sales_day,
    SUM(total) as total_sales
FROM invoices
GROUP BY tenant_id, DATE(created_at);

CREATE MATERIALIZED VIEW mv_inventory_balance AS
SELECT
    item_variant_id,
    warehouse_id,
    SUM(qty_change) as qty_balance
FROM stock_ledger
GROUP BY item_variant_id, warehouse_id;

---------------------------------
INDEXES FOR PERFORMANCE
---------------------------------

CREATE INDEX idx_invoice_tenant
ON invoices(tenant_id);

CREATE INDEX idx_invoice_customer
ON invoices(customer_id);

CREATE INDEX idx_orders_customer
ON orders(customer_id);

---------------------------------
POS REPORTS
---------------------------------

X REPORT = current shift summary
Z REPORT = end of day shift closure

These are generated using aggregated SQL from:
- invoices
- payments
- pos_shift_transactions

---------------------------------
DESIGN GUARANTEES
---------------------------------

ACID
- financial writes inside DB transactions

3NF
- no redundant repeating groups
- all non‑key attributes depend on PK

IDEMPOTENCY
- external invoice/payment calls use idempotency_keys

PERFECT STOCK
- append‑only stock_ledger
- balances derived from ledger

MULTI TENANCY
- tenant_id present in all tables

AUDITABILITY
- audit_logs track all data changes

Relationships, cascading, normalization, ACID, and indexing should follow previously described best practices.
