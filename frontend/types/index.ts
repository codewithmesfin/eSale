export interface User {
  id: string;
  email: string;
  first_name?: string;
  last_name?: string;
  is_active: boolean;
  is_super_admin: boolean;
  tenant_id?: string;
}

export interface Tenant {
  id: string;
  name: string;
  legal_name?: string;
  email?: string;
  created_at?: string;
}

export interface Role {
  id: string;
  name: string;
  description?: string;
}

export interface Permission {
  id: string;
  resource: string;
  action: string;
  description?: string;
}

export interface Item {
  id: string;
  type: string;
  item_code: string;
  name: string;
  unit?: string;
  default_price?: number;
}

export interface ItemVariant {
  id: string;
  item_id: string;
  sku: string;
  barcode?: string;
  attributes: Record<string, any>;
  unit?: string;
  default_price: number;
  cost_price: number;
  is_active: boolean;
}

export interface Warehouse {
  id: string;
  name: string;
  code?: string;
  location?: string;
}

export interface Invoice {
  id: string;
  invoice_number: string;
  customer_id: string;
  status: string;
  grand_total: number;
  tax_total?: number;
  discount_total?: number;
  created_at: string;
}

export interface Order {
  id: string;
  order_number: string;
  customer_id?: string;
  status: string;
  grand_total: number;
  created_at: string;
}

export interface POSShift {
  id: string;
  pos_terminal_id: string;
  opened_by?: string;
  opened_at: string;
  closed_at?: string;
  opening_cash: number;
  expected_cash: number;
  actual_cash: number;
  status: string;
}

export interface POSTerminal {
  id: string;
  name: string;
  terminal_code?: string;
  location?: string;
  is_active: boolean;
}

export interface AuthToken {
  access_token: string;
  refresh_token: string;
  token_type: string;
}
