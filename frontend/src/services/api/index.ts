import api from './axios';
import {
  User, UserCreate, UserUpdate, Token,
  Tenant, TenantCreate,
  Company, CompanyCreate,
  Role, RoleCreate,
  Permission, PermissionCreate,
  Item, ItemCreate, ItemUpdate,
  Warehouse, WarehouseCreate, WarehouseUpdate,
  Party, PartyCreate,
  Order, OrderCreate,
  POSTerminal, POSTerminalCreate,
  POSShift, POSShiftCreate, POSShiftClose,
  Invoice, InvoiceCreate, InvoiceUpdate,
  Payment, PaymentCreate,
  PaymentMethod, PaymentMethodCreate,
  Receipt, ReceiptCreate,
  TaxCode, TaxCodeCreate,
  CreditNote, CreditNoteCreate,
  DebitNote, DebitNoteCreate,
  Return, ReturnCreate,
  ActivityLog,
  APICredential, APICredentialCreate,
  EInvoiceCredential, EInvoiceCredentialCreate,
  DashboardSummary,
  PaginatedResponse,
  QueryParams
} from '@/types';

// Auth API
export const authAPI = {
  login: async (username: string, password: string): Promise<Token> => {
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);
    const response = await api.post<Token>('/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    });
    return response.data;
  },
  
  signup: async (data: UserCreate): Promise<User> => {
    const response = await api.post<User>('/auth/signup', data);
    return response.data;
  },
  
  me: async (): Promise<User> => {
    const response = await api.get<User>('/auth/me');
    return response.data;
  },
  
  requestPasswordReset: async (email: string): Promise<{ message: string; token?: string }> => {
    const response = await api.post('/auth/request-password-reset', { email });
    return response.data;
  },
  
  resetPassword: async (token: string, newPassword: string): Promise<{ message: string }> => {
    const response = await api.post('/auth/reset-password', { token, new_password: newPassword });
    return response.data;
  },
  
  refresh: async (refreshToken: string): Promise<Token> => {
    const response = await api.post<Token>('/auth/refresh', { refresh_token: refreshToken });
    return response.data;
  },
};

// Users API
export const usersAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<User>> => {
    const response = await api.get<PaginatedResponse<User>>('/users', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<User> => {
    const response = await api.get<User>(`/users/${id}`);
    return response.data;
  },
  
  create: async (data: UserCreate): Promise<User> => {
    const response = await api.post<User>('/users', data);
    return response.data;
  },
  
  update: async (id: string, data: UserUpdate): Promise<User> => {
    const response = await api.patch<User>(`/users/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/users/${id}`);
  },
};

// Tenants API
export const tenantsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Tenant>> => {
    const response = await api.get<PaginatedResponse<Tenant>>('/tenants', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Tenant> => {
    const response = await api.get<Tenant>(`/tenants/${id}`);
    return response.data;
  },
  
  create: async (data: TenantCreate): Promise<Tenant> => {
    const response = await api.post<Tenant>('/tenants', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<TenantCreate>): Promise<Tenant> => {
    const response = await api.patch<Tenant>(`/tenants/${id}`, data);
    return response.data;
  },
};

// Companies API
export const companiesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Company>> => {
    const response = await api.get<PaginatedResponse<Company>>('/companies', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Company> => {
    const response = await api.get<Company>(`/companies/${id}`);
    return response.data;
  },
  
  create: async (data: CompanyCreate): Promise<Company> => {
    const response = await api.post<Company>('/companies', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<CompanyCreate>): Promise<Company> => {
    const response = await api.patch<Company>(`/companies/${id}`, data);
    return response.data;
  },
};

// Roles API
export const rolesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Role>> => {
    const response = await api.get<PaginatedResponse<Role>>('/roles', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Role> => {
    const response = await api.get<Role>(`/roles/${id}`);
    return response.data;
  },
  
  create: async (data: RoleCreate): Promise<Role> => {
    const response = await api.post<Role>('/roles', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<RoleCreate>): Promise<Role> => {
    const response = await api.patch<Role>(`/roles/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/roles/${id}`);
  },
};

// Permissions API
export const permissionsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Permission>> => {
    const response = await api.get<PaginatedResponse<Permission>>('/permissions', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Permission> => {
    const response = await api.get<Permission>(`/permissions/${id}`);
    return response.data;
  },
  
  create: async (data: PermissionCreate): Promise<Permission> => {
    const response = await api.post<Permission>('/permissions', data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/permissions/${id}`);
  },
};

// Items API
export const itemsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Item>> => {
    const response = await api.get<PaginatedResponse<Item>>('/items', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Item> => {
    const response = await api.get<Item>(`/items/${id}`);
    return response.data;
  },
  
  create: async (data: ItemCreate): Promise<Item> => {
    const response = await api.post<Item>('/items', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<ItemUpdate>): Promise<Item> => {
    const response = await api.patch<Item>(`/items/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/items/${id}`);
  },
};

// Warehouses API
export const warehousesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Warehouse>> => {
    const response = await api.get<PaginatedResponse<Warehouse>>('/warehouses', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Warehouse> => {
    const response = await api.get<Warehouse>(`/warehouses/${id}`);
    return response.data;
  },
  
  create: async (data: WarehouseCreate): Promise<Warehouse> => {
    const response = await api.post<Warehouse>('/warehouses', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<WarehouseUpdate>): Promise<Warehouse> => {
    const response = await api.patch<Warehouse>(`/warehouses/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/warehouses/${id}`);
  },
};

// Parties API (Customers/Suppliers)
export const partiesAPI = {
  list: async (params?: QueryParams & { party_type?: string }): Promise<PaginatedResponse<Party>> => {
    const response = await api.get<PaginatedResponse<Party>>('/parties', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Party> => {
    const response = await api.get<Party>(`/parties/${id}`);
    return response.data;
  },
  
  create: async (data: PartyCreate): Promise<Party> => {
    const response = await api.post<Party>('/parties', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<PartyCreate>): Promise<Party> => {
    const response = await api.patch<Party>(`/parties/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/parties/${id}`);
  },
};

// Orders API
export const ordersAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Order>> => {
    const response = await api.get<PaginatedResponse<Order>>('/orders', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Order> => {
    const response = await api.get<Order>(`/orders/${id}`);
    return response.data;
  },
  
  create: async (data: OrderCreate): Promise<Order> => {
    const response = await api.post<Order>('/orders', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<OrderCreate>): Promise<Order> => {
    const response = await api.patch<Order>(`/orders/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/orders/${id}`);
  },
  
  confirm: async (id: string): Promise<Order> => {
    const response = await api.post<Order>(`/orders/${id}/confirm`);
    return response.data;
  },
  
  cancel: async (id: string): Promise<Order> => {
    const response = await api.post<Order>(`/orders/${id}/cancel`);
    return response.data;
  },
};

// POS Terminals API
export const posTerminalsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<POSTerminal>> => {
    const response = await api.get<PaginatedResponse<POSTerminal>>('/pos-terminals', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<POSTerminal> => {
    const response = await api.get<POSTerminal>(`/pos-terminals/${id}`);
    return response.data;
  },
  
  create: async (data: POSTerminalCreate): Promise<POSTerminal> => {
    const response = await api.post<POSTerminal>('/pos-terminals', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<POSTerminalCreate>): Promise<POSTerminal> => {
    const response = await api.patch<POSTerminal>(`/pos-terminals/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/pos-terminals/${id}`);
  },
};

// POS Shifts API
export const posShiftsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<POSShift>> => {
    const response = await api.get<PaginatedResponse<POSShift>>('/pos-shifts', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<POSShift> => {
    const response = await api.get<POSShift>(`/pos-shifts/${id}`);
    return response.data;
  },
  
  open: async (data: POSShiftCreate): Promise<POSShift> => {
    const response = await api.post<POSShift>('/pos-shifts', data);
    return response.data;
  },
  
  close: async (id: string, data: POSShiftClose): Promise<POSShift> => {
    const response = await api.post<POSShift>(`/pos-shifts/${id}/close`, data);
    return response.data;
  },
  
  getXReport: async (id: string): Promise<any> => {
    const response = await api.get(`/pos-shifts/${id}/x-report`);
    return response.data;
  },
  
  getZReport: async (id: string): Promise<any> => {
    const response = await api.get(`/pos-shifts/${id}/z-report`);
    return response.data;
  },
};

// Invoices API
export const invoicesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Invoice>> => {
    const response = await api.get<PaginatedResponse<Invoice>>('/invoices', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Invoice> => {
    const response = await api.get<Invoice>(`/invoices/${id}`);
    return response.data;
  },
  
  create: async (data: InvoiceCreate): Promise<Invoice> => {
    const response = await api.post<Invoice>('/invoices', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<InvoiceUpdate>): Promise<Invoice> => {
    const response = await api.patch<Invoice>(`/invoices/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/invoices/${id}`);
  },
  
  confirm: async (id: string): Promise<Invoice> => {
    const response = await api.post<Invoice>(`/invoices/${id}/confirm`);
    return response.data;
  },
  
  cancel: async (id: string): Promise<Invoice> => {
    const response = await api.post<Invoice>(`/invoices/${id}/cancel`);
    return response.data;
  },
  
  pay: async (id: string, paymentId: string): Promise<void> => {
    await api.post(`/invoices/${id}/pay`, { payment_id: paymentId });
  },
};

// Payments API
export const paymentsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Payment>> => {
    const response = await api.get<PaginatedResponse<Payment>>('/payments', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Payment> => {
    const response = await api.get<Payment>(`/payments/${id}`);
    return response.data;
  },
  
  create: async (data: PaymentCreate): Promise<Payment> => {
    const response = await api.post<Payment>('/payments', data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/payments/${id}`);
  },
};

// Payment Methods API
export const paymentMethodsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<PaymentMethod>> => {
    const response = await api.get<PaginatedResponse<PaymentMethod>>('/payment-methods', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<PaymentMethod> => {
    const response = await api.get<PaymentMethod>(`/payment-methods/${id}`);
    return response.data;
  },
  
  create: async (data: PaymentMethodCreate): Promise<PaymentMethod> => {
    const response = await api.post<PaymentMethod>('/payment-methods', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<PaymentMethodCreate>): Promise<PaymentMethod> => {
    const response = await api.patch<PaymentMethod>(`/payment-methods/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/payment-methods/${id}`);
  },
};

// Receipts API
export const receiptsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Receipt>> => {
    const response = await api.get<PaginatedResponse<Receipt>>('/receipts', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Receipt> => {
    const response = await api.get<Receipt>(`/receipts/${id}`);
    return response.data;
  },
  
  create: async (data: ReceiptCreate): Promise<Receipt> => {
    const response = await api.post<Receipt>('/receipts', data);
    return response.data;
  },
  
  cancel: async (id: string): Promise<Receipt> => {
    const response = await api.post<Receipt>(`/receipts/${id}/cancel`);
    return response.data;
  },
};

// Tax Codes API
export const taxCodesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<TaxCode>> => {
    const response = await api.get<PaginatedResponse<TaxCode>>('/tax-codes', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<TaxCode> => {
    const response = await api.get<TaxCode>(`/tax-codes/${id}`);
    return response.data;
  },
  
  create: async (data: TaxCodeCreate): Promise<TaxCode> => {
    const response = await api.post<TaxCode>('/tax-codes', data);
    return response.data;
  },
  
  update: async (id: string, data: Partial<TaxCodeCreate>): Promise<TaxCode> => {
    const response = await api.patch<TaxCode>(`/tax-codes/${id}`, data);
    return response.data;
  },
  
  delete: async (id: string): Promise<void> => {
    await api.delete(`/tax-codes/${id}`);
  },
};

// Credit Notes API
export const creditNotesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<CreditNote>> => {
    const response = await api.get<PaginatedResponse<CreditNote>>('/credit-notes', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<CreditNote> => {
    const response = await api.get<CreditNote>(`/credit-notes/${id}`);
    return response.data;
  },
  
  create: async (data: CreditNoteCreate): Promise<CreditNote> => {
    const response = await api.post<CreditNote>('/credit-notes', data);
    return response.data;
  },
  
  approve: async (id: string): Promise<CreditNote> => {
    const response = await api.post<CreditNote>(`/credit-notes/${id}/approve`);
    return response.data;
  },
  
  apply: async (id: string, invoiceId: string): Promise<CreditNote> => {
    const response = await api.post<CreditNote>(`/credit-notes/${id}/apply`, { invoice_id: invoiceId });
    return response.data;
  },
};

// Debit Notes API
export const debitNotesAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<DebitNote>> => {
    const response = await api.get<PaginatedResponse<DebitNote>>('/debit-notes', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<DebitNote> => {
    const response = await api.get<DebitNote>(`/debit-notes/${id}`);
    return response.data;
  },
  
  create: async (data: DebitNoteCreate): Promise<DebitNote> => {
    const response = await api.post<DebitNote>('/debit-notes', data);
    return response.data;
  },
  
  approve: async (id: string): Promise<DebitNote> => {
    const response = await api.post<DebitNote>(`/debit-notes/${id}/approve`);
    return response.data;
  },
  
  apply: async (id: string, invoiceId: string): Promise<DebitNote> => {
    const response = await api.post<DebitNote>(`/debit-notes/${id}/apply`, { invoice_id: invoiceId });
    return response.data;
  },
};

// Returns API
export const returnsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<Return>> => {
    const response = await api.get<PaginatedResponse<Return>>('/returns', { params });
    return response.data;
  },
  
  get: async (id: string): Promise<Return> => {
    const response = await api.get<Return>(`/returns/${id}`);
    return response.data;
  },
  
  create: async (data: ReturnCreate): Promise<Return> => {
    const response = await api.post<Return>('/returns', data);
    return response.data;
  },
  
  approve: async (id: string): Promise<Return> => {
    const response = await api.post<Return>(`/returns/${id}/approve`);
    return response.data;
  },
  
  reject: async (id: string): Promise<Return> => {
    const response = await api.post<Return>(`/returns/${id}/reject`);
    return response.data;
  },
};

// Activity Logs API
export const activityLogsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<ActivityLog>> => {
    const response = await api.get<PaginatedResponse<ActivityLog>>('/activity-logs', { params });
    return response.data;
  },
  
  get: async (id: number): Promise<ActivityLog> => {
    const response = await api.get<ActivityLog>(`/activity-logs/${id}`);
    return response.data;
  },
};

// API Credentials API
export const apiCredentialsAPI = {
  list: async (params?: QueryParams): Promise<PaginatedResponse<APICredential>> => {
    const response = await api.get<PaginatedResponse<APICredential>>('/api-credentials', { params });
    return response.data;
  },
  
  create: async (data: APICredentialCreate): Promise<APICredential> => {
    const response = await api.post<APICredential>('/api-credentials', data);
    return response.data;
  },
  
  revoke: async (id: string): Promise<void> => {
    await api.delete(`/api-credentials/${id}`);
  },
};

// E-Invoice Credentials API
export const eInvoiceCredentialsAPI = {
  get: async (): Promise<EInvoiceCredential> => {
    const response = await api.get<EInvoiceCredential>('/einvoice-credentials');
    return response.data;
  },
  
  create: async (data: EInvoiceCredentialCreate): Promise<EInvoiceCredential> => {
    const response = await api.post<EInvoiceCredential>('/einvoice-credentials', data);
    return response.data;
  },
  
  update: async (data: Partial<EInvoiceCredentialCreate>): Promise<EInvoiceCredential> => {
    const response = await api.patch<EInvoiceCredential>('/einvoice-credentials', data);
    return response.data;
  },
};

// Reports API
export const reportsAPI = {
  getDashboardSummary: async (): Promise<DashboardSummary> => {
    const response = await api.get<DashboardSummary>('/reports/summary');
    return response.data;
  },
  
  getSalesReport: async (params?: { start_date?: string; end_date?: string }): Promise<any> => {
    const response = await api.get('/reports/sales', { params });
    return response.data;
  },
  
  getInventoryReport: async (params?: { warehouse_id?: string }): Promise<any> => {
    const response = await api.get('/reports/inventory', { params });
    return response.data;
  },
  
  getProfitLoss: async (params?: { start_date?: string; end_date?: string }): Promise<any> => {
    const response = await api.get('/reports/profit-loss', { params });
    return response.data;
  },
};
