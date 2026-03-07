# eSales API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication

### Getting Started
1. **Signup**: Create a new user account
2. **Login**: Get access and refresh tokens
3. **Use Token**: Include the access token in the Authorization header

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Register a new user |
| POST | `/auth/login` | Login and get tokens |
| GET | `/auth/me` | Get current user info |
| POST | `/auth/refresh` | Refresh access token |
| POST | `/auth/request-password-reset` | Request password reset |
| POST | `/auth/reset-password` | Reset password |

### Example: Login Request
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=test123"
```

Response:
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer"
}
```

### Using the Token
Include the token in all requests to protected endpoints:
```bash
curl -X GET http://localhost:8000/api/v1/items/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## Quick Reference: All Endpoints

### Public Endpoints (No Auth Required)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Register new user |
| POST | `/auth/login` | Login |

### Protected Endpoints (Require Bearer Token)

#### Tenants
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tenants/` | Create tenant |
| GET | `/tenants/` | List tenants |

#### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/users/` | Create user |
| GET | `/users/` | List users |

#### Roles & Permissions
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/roles/` | Create role |
| GET | `/roles/` | List roles |
| POST | `/permissions/` | Create permission |
| GET | `/permissions/` | List permissions |
| POST | `/role-permissions/` | Assign permission to role |
| GET | `/role-permissions/` | List role permissions |

#### Companies
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/companies/` | Create company |
| GET | `/companies/` | List companies |
| GET | `/companies/{id}` | Get company |
| PUT | `/companies/{id}` | Update company |
| DELETE | `/companies/{id}` | Delete company |

#### Items (Products/Services)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/items/` | Create item |
| GET | `/items/` | List items |
| GET | `/items/{id}` | Get item |
| PUT | `/items/{id}` | Update item |
| DELETE | `/items/{id}` | Delete item |

#### Warehouses
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/warehouses/` | Create warehouse |
| GET | `/warehouses/` | List warehouses |
| GET | `/warehouses/{id}` | Get warehouse |
| PUT | `/warehouses/{id}` | Update warehouse |
| DELETE | `/warehouses/{id}` | Delete warehouse |

#### Parties (Customers/Suppliers)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/parties/` | Create party |
| GET | `/parties/` | List parties |
| GET | `/parties/{id}` | Get party |
| PUT | `/parties/{id}` | Update party |
| DELETE | `/parties/{id}` | Delete party |

#### Tax Codes
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tax-codes/` | Create tax code |
| GET | `/tax-codes/` | List tax codes |
| GET | `/tax-codes/{id}` | Get tax code |
| PUT | `/tax-codes/{id}` | Update tax code |
| DELETE | `/tax-codes/{id}` | Delete tax code |

**Note**: Tax type must be one of: `VAT`, `EXCISE`, `WITHHOLD`

#### Payment Methods
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/payment-methods/` | Create payment method |
| GET | `/payment-methods/` | List payment methods |
| GET | `/payment-methods/{id}` | Get payment method |
| PUT | `/payment-methods/{id}` | Update payment method |
| DELETE | `/payment-methods/{id}` | Delete payment method |

#### Invoices
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/invoices/` | Create invoice |
| GET | `/invoices/` | List invoices |
| GET | `/invoices/{id}` | Get invoice |
| PUT | `/invoices/{id}` | Update invoice |
| DELETE | `/invoices/{id}` | Delete invoice |

**Note**: Requires `X-Idempotency-Key` header for idempotent requests

#### Payments
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/payments/` | Create payment |
| GET | `/payments/` | List payments |
| GET | `/payments/{id}` | Get payment |
| PUT | `/payments/{id}` | Update payment |
| DELETE | `/payments/{id}` | Delete payment |

#### Receipts
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/receipts/` | Create receipt |
| GET | `/receipts/` | List receipts |
| GET | `/receipts/{id}` | Get receipt |

#### Orders
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/orders/` | Create order |
| GET | `/orders/` | List orders |
| GET | `/orders/{id}` | Get order |
| PUT | `/orders/{id}` | Update order |
| DELETE | `/orders/{id}` | Delete order |
| GET | `/orders/{id}/items` | Get order items |
| POST | `/orders/{id}/items` | Add item to order |

#### POS Terminals
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/pos-terminals/` | Create POS terminal |
| GET | `/pos-terminals/` | List POS terminals |
| GET | `/pos-terminals/{id}` | Get POS terminal |
| PUT | `/pos-terminals/{id}` | Update POS terminal |
| DELETE | `/pos-terminals/{id}` | Delete POS terminal |

#### POS Shifts
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/pos-shifts/open` | Open a shift |
| POST | `/pos-shifts/{id}/close` | Close a shift |
| GET | `/pos-shifts/` | List shifts |
| GET | `/pos-shifts/{id}` | Get shift |
| GET | `/pos-shifts/{id}/transactions` | Get shift transactions |
| POST | `/pos-shifts/transactions` | Create transaction |

#### Reports
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/reports/x-report/{shift_id}` | Get X-Report |
| GET | `/reports/z-report/{shift_id}` | Get Z-Report |
| GET | `/reports/daily-sales` | Get daily sales |
| GET | `/reports/inventory-balance` | Get inventory balance |

#### Credit Notes
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/credit-notes/?invoice_id=...&amount=...&reason=...` | Create credit note |
| GET | `/credit-notes/` | List credit notes |

#### Debit Notes
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/debit-notes/?invoice_id=...&amount=...&reason=...` | Create debit note |
| GET | `/debit-notes/` | List debit notes |

#### Returns
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/returns/?invoice_id=...&item_id=...&quantity=...&reason=...` | Create return |
| GET | `/returns/` | List returns |

#### Withholdings
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/withholdings/?receipt_number=...&amount=...` | Create withholding |
| GET | `/withholdings/` | List withholdings |

#### API Credentials
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api-credentials/` | Create API credential |
| GET | `/api-credentials/` | List API credentials |

#### E-Invoice Credentials
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/einvoice-credentials/` | Create e-invoice credential |
| GET | `/einvoice-credentials/` | List e-invoice credentials |

#### Invoice Payments
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/invoice-payments/?invoice_id=...&payment_id=...&amount_applied=...` | Link payment to invoice |
| GET | `/invoice-payments/` | List invoice payments |

#### Activity Logs
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/activity-logs/` | List activity logs |

#### Extra (Discounts, BOMs, Restaurant)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/extra/discounts` | Create discount |
| GET | `/extra/discounts` | List discounts |
| POST | `/extra/discount-applications` | Apply discount |
| GET | `/extra/discount-applications` | List discount applications |
| POST | `/extra/boms` | Create bill of materials |
| GET | `/extra/boms` | List bills of materials |
| GET | `/extra/boms/{id}` | Get bill of materials |
| GET | `/extra/boms/{id}/items` | Get BOM items |
| POST | `/extra/restaurant/tables` | Create restaurant table |
| GET | `/extra/restaurant/tables` | List restaurant tables |
| POST | `/extra/restaurant/waiter-assignments` | Create waiter assignment |
| GET | `/extra/restaurant/waiter-assignments` | List waiter assignments |

---

## Common Issues & Solutions

### 1. Database Schema Mismatch
If you get errors like "column does not exist", the database schema may be out of sync. 
Run the following to reset:
```bash
docker-compose exec -T db psql -U esales -d esales -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
docker-compose restart web
```

### 2. Tax Code Validation
Tax codes require `tax_type` to be one of: `VAT`, `EXCISE`, `WITHHOLD`

### 3. Query Parameters
Some endpoints (credit notes, debit notes, returns, etc.) use query parameters instead of body:
```bash
POST /credit-notes/?invoice_id=xxx&amount=50&reason=Customer%20return
```

### 4. Idempotency
For invoices and payments, use the `X-Idempotency-Key` header to prevent duplicate creations:
```bash
-H "X-Idempotency-Key: unique-key-123"
```

---

## Postman Collection

Import the file `eSales_API_Postman_Collection.json` into Postman for a complete collection with all endpoints and example payloads.

### Postman Setup
1. Open Postman
2. File > Import
3. Select `eSales_API_Postman_Collection.json`
4. Update the `accessToken` variable after login
5. Update other variables (customer_id, item_id, etc.) as needed

---

## Server Information

- **Base URL**: http://localhost:8000
- **Health Check**: http://localhost:8000/healthz
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **Database**: PostgreSQL on localhost:5432
- **Cache/Queue**: Redis on localhost:6379
