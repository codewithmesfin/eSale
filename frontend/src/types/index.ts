// User Types
export interface User {
  id: string;
  email: string;
  first_name?: string;
  last_name?: string;
  full_name?: string;
  is_active: boolean;
  is_super_admin: boolean;
  tenant_id?: string;
  company_id?: string;
  created_at?: string;
}

export interface UserCreate {
  email: string;
  password: string;
  first_name?: string;
  last_name?: string;
}

export interface UserUpdate {
  email?: string;
  first_name?: string;
  last_name?: string;
  is_active?: boolean;
}

export interface Token {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

// Tenant Types
export interface Tenant {
  id: string;
  name: string;
  logo_url?: string;
  created_at?: string;
}

export interface TenantCreate {
  name: string;
  logo_url?: string;
}

// Company Types
export interface Company {
  id: string;
  tenant_id: string;
  name: string;
  is_main_company: boolean;
  created_at?: string;
}

export interface CompanyCreate {
  name: string;
  is_main_company?: boolean;
}

// Role Types
export interface Role {
  id: string;
  tenant_id?: string;
  name: string;
  description?: string;
  created_at?: string;
}

export interface RoleCreate {
  name: string;
  description?: string;
}

// Permission Types
export interface Permission {
  id: string;
  name: string;
  resource: string;
  action: string;
  description?: string;
}

export interface PermissionCreate {
  resource: string;
  action: string;
  description?: string;
}

// Item Types
export interface Item {
  id: string;
  type: string;
  item_code: string;
  name: string;
  description?: string;
  unit?: string;
  default_price?: number;
  is_service?: boolean;
  is_active?: boolean;
  created_at?: string;
}

export interface ItemCreate {
  type: string;
  item_code: string;
  name: string;
  description?: string;
  unit?: string;
  default_price?: number;
}

export interface ItemUpdate {
  type?: string;
  item_code?: string;
  name?: string;
  description?: string;
  unit?: string;
  default_price?: number;
}

// Item Variant Types
export interface ItemVariant {
  id: string;
  item_id: string;
  variant_code: string;
  name: string;
  price?: number;
  sku?: string;
}

export interface ItemVariantCreate {
  item_id: string;
  variant_code: string;
  name: string;
  price?: number;
  sku?: string;
}

// Warehouse Types
export interface Warehouse {
  id: string;
  tenant_id?: string;
  name: string;
  code: string;
  address?: string;
  is_default?: boolean;
  is_active?: boolean;
  created_at?: string;
}

export interface WarehouseCreate {
  name: string;
  code: string;
  address?: string;
  is_default?: boolean;
}

export interface WarehouseUpdate {
  name?: string;
  code?: string;
  address?: string;
  is_default?: boolean;
  is_active?: boolean;
}

// Inventory Ledger Types
export interface InventoryLedger {
  id: string;
  item_id: string;
  warehouse_id: string;
  variant_id?: string;
  transaction_type: string;
  quantity: number;
  balance_after: number;
  reference_id?: string;
  reference_type?: string;
  notes?: string;
  created_at?: string;
  item?: Item;
  warehouse?: Warehouse;
}

// Party (Customer/Supplier) Types
export interface Party {
  id: string;
  tenant_id?: string;
  name: string;
  party_type: 'customer' | 'supplier' | 'both';
  tin?: string;
  phone?: string;
  email?: string;
  address?: string;
  is_active?: boolean;
  credit_limit?: number;
  created_at?: string;
}

export interface PartyCreate {
  name: string;
  party_type: 'customer' | 'supplier' | 'both';
  tin?: string;
  phone?: string;
  email?: string;
  address?: string;
  credit_limit?: number;
}

// Order Types
export interface Order {
  id: string;
  order_number: string;
  order_type: 'sale' | 'purchase' | 'return';
  party_id: string;
  status: 'draft' | 'confirmed' | 'completed' | 'cancelled';
  total_amount: number;
  discount_amount?: number;
  tax_amount?: number;
  grand_total: number;
  notes?: string;
  created_at?: string;
  party?: Party;
  items?: OrderItem[];
}

export interface OrderItem {
  id: string;
  order_id: string;
  item_id: string;
  variant_id?: string;
  quantity: number;
  unit_price: number;
  discount?: number;
  tax_rate?: number;
  tax_amount?: number;
  total: number;
  item?: Item;
}

export interface OrderCreate {
  order_type: 'sale' | 'purchase' | 'return';
  party_id: string;
  items: {
    item_id: string;
    variant_id?: string;
    quantity: number;
    unit_price: number;
    discount?: number;
  }[];
  notes?: string;
}

// POS Types
export interface POSTerminal {
  id: string;
  name: string;
  warehouse_id: string;
  is_active: boolean;
  created_at?: string;
}

export interface POSTerminalCreate {
  name: string;
  warehouse_id: string;
}

export interface POSShift {
  id: string;
  terminal_id: string;
  user_id: string;
  opened_at: string;
  closed_at?: string;
  opening_amount: number;
  closing_amount?: number;
  expected_amount?: number;
  variance?: number;
  status: 'open' | 'closed';
  notes?: string;
}

export interface POSShiftCreate {
  terminal_id: string;
  opening_amount: number;
}

export interface POSShiftClose {
  closing_amount: number;
  notes?: string;
}

// Invoice Types
export interface Invoice {
  id: string;
  invoice_number: string;
  customer_id: string;
  status: 'draft' | 'confirmed' | 'paid' | 'cancelled' | 'overdue';
  currency: string;
  subtotal: number;
  discount_amount?: number;
  tax_amount?: number;
  grand_total: number;
  paid_amount?: number;
  due_amount?: number;
  due_date?: string;
  notes?: string;
  created_at?: string;
  customer?: Party;
  items?: InvoiceItem[];
}

export interface InvoiceItem {
  id: string;
  item_id: string;
  variant_id?: string;
  item_name: string;
  quantity: number;
  unit_price: number;
  discount?: number;
  tax_rate?: number;
  tax_amount?: number;
  total: number;
}

export interface InvoiceCreate {
  customer_id: string;
  currency?: string;
  due_date?: string;
  items: {
    item_id: string;
    variant_id?: string;
    quantity: number;
    unit_price: number;
    discount?: number;
  }[];
  notes?: string;
}

export interface InvoiceUpdate {
  status?: string;
  due_date?: string;
  notes?: string;
}

// Payment Types
export interface Payment {
  id: string;
  payment_number: string;
  party_id: string;
  payment_type: 'receive' | 'pay';
  amount: number;
  payment_method_id: string;
  reference_type?: string;
  reference_id?: string;
  status: 'completed' | 'pending' | 'failed';
  notes?: string;
  created_at?: string;
  party?: Party;
  payment_method?: PaymentMethod;
}

export interface PaymentCreate {
  party_id: string;
  payment_type: 'receive' | 'pay';
  amount: number;
  payment_method_id: string;
  reference_type?: string;
  reference_id?: string;
  notes?: string;
}

// Payment Method Types
export interface PaymentMethod {
  id: string;
  name: string;
  type: 'cash' | 'bank_transfer' | 'card' | 'mobile_money' | 'cheque' | 'other';
  is_active: boolean;
  created_at?: string;
}

export interface PaymentMethodCreate {
  name: string;
  type: 'cash' | 'bank_transfer' | 'card' | 'mobile_money' | 'cheque' | 'other';
}

// Invoice Payment Types
export interface InvoicePayment {
  id: string;
  invoice_id: string;
  payment_id: string;
  amount: number;
  created_at?: string;
  invoice?: Invoice;
  payment?: Payment;
}

// Receipt Types
export interface Receipt {
  id: string;
  receipt_number: string;
  receipt_type: 'sale' | 'withholding';
  party_id: string;
  total_amount: number;
  tax_withheld?: number;
  status: 'draft' | 'issued' | 'cancelled';
  created_at?: string;
  party?: Party;
}

export interface ReceiptCreate {
  receipt_type: 'sale' | 'withholding';
  party_id: string;
  invoice_ids: string[];
}

// Tax Types
export interface TaxCode {
  id: string;
  code: string;
  name: string;
  rate: number;
  type: 'percentage' | 'fixed';
  is_active: boolean;
  created_at?: string;
}

export interface TaxCodeCreate {
  code: string;
  name: string;
  rate: number;
  type: 'percentage' | 'fixed';
}

// Credit Note Types
export interface CreditNote {
  id: string;
  credit_note_number: string;
  invoice_id?: string;
  party_id: string;
  amount: number;
  reason?: string;
  status: 'draft' | 'approved' | 'applied';
  created_at?: string;
  invoice?: Invoice;
  party?: Party;
}

export interface CreditNoteCreate {
  invoice_id?: string;
  party_id: string;
  amount: number;
  reason?: string;
}

// Debit Note Types
export interface DebitNote {
  id: string;
  debit_note_number: string;
  invoice_id?: string;
  party_id: string;
  amount: number;
  reason?: string;
  status: 'draft' | 'approved' | 'applied';
  created_at?: string;
  invoice?: Invoice;
  party?: Party;
}

export interface DebitNoteCreate {
  invoice_id?: string;
  party_id: string;
  amount: number;
  reason?: string;
}

// Return Types
export interface Return {
  id: string;
  return_number: string;
  order_id?: string;
  invoice_id?: string;
  party_id: string;
  return_type: 'sale' | 'purchase';
  amount: number;
  reason?: string;
  status: 'pending' | 'approved' | 'rejected';
  created_at?: string;
  party?: Party;
}

export interface ReturnCreate {
  order_id?: string;
  invoice_id?: string;
  party_id: string;
  return_type: 'sale' | 'purchase';
  items: {
    item_id: string;
    quantity: number;
  }[];
  amount: number;
  reason?: string;
}

// Activity Log Types
export interface ActivityLog {
  id: number;
  tenant_id?: string;
  company_id?: string;
  user_id?: string;
  action: string;
  entity_type: string;
  entity_id?: string;
  old_value?: Record<string, unknown>;
  new_value?: Record<string, unknown>;
  created_at?: string;
  user?: User;
}

// API Credential Types
export interface APICredential {
  id: string;
  name: string;
  key_prefix: string;
  is_active: boolean;
  last_used_at?: string;
  created_at?: string;
}

export interface APICredentialCreate {
  name: string;
}

// E-Invoice Credential Types
export interface EInvoiceCredential {
  id: string;
  company_id?: string;
  client_id?: string;
  client_secret?: string;
  api_key?: string;
  tin?: string;
  is_active: boolean;
  created_at?: string;
}

export interface EInvoiceCredentialCreate {
  client_id?: string;
  client_secret?: string;
  api_key?: string;
  tin?: string;
}

// Report Types
export interface DashboardSummary {
  total_sales: number;
  total_orders: number;
  total_customers: number;
  total_products: number;
  low_stock_count: number;
  pending_invoices: number;
}

export interface SalesReport {
  period: string;
  total_sales: number;
  order_count: number;
  average_order_value: number;
}

export interface InventoryReport {
  item_id: string;
  item_name: string;
  warehouse_id: string;
  warehouse_name: string;
  opening_balance: number;
  total_in: number;
  total_out: number;
  closing_balance: number;
}

// Pagination Types
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface QueryParams {
  page?: number;
  page_size?: number;
  search?: string;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
}

// API Error Types
export interface APIError {
  detail: string;
  code?: string;
  field_errors?: Record<string, string[]>;
}
