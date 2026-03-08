from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import datetime
from decimal import Decimal


# Item Variant Schemas
class ItemVariantBase(BaseModel):
    item_id: UUID
    sku: str
    barcode: Optional[str] = None
    attributes: Optional[Dict[str, Any]] = {}
    unit: Optional[str] = None
    default_price: Decimal = Field(default=0, ge=0)
    cost_price: Decimal = Field(default=0, ge=0)
    is_active: bool = True


class ItemVariantCreate(ItemVariantBase):
    pass


class ItemVariantUpdate(BaseModel):
    sku: Optional[str] = None
    barcode: Optional[str] = None
    attributes: Optional[Dict[str, Any]] = None
    unit: Optional[str] = None
    default_price: Optional[Decimal] = Field(default=None, ge=0)
    cost_price: Optional[Decimal] = Field(default=None, ge=0)
    is_active: Optional[bool] = None


class ItemVariantResponse(ItemVariantBase):
    id: UUID
    tenant_id: Optional[UUID] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Order Schemas
class OrderItemBase(BaseModel):
    item_id: Optional[UUID] = None
    item_variant_id: Optional[UUID] = None
    line_number: int
    product_description: Optional[str] = None
    quantity: Decimal = Field(gt=0)
    unit: Optional[str] = None
    unit_price: Decimal = Field(default=0, ge=0)
    discount: Decimal = Field(default=0, ge=0)
    tax_code: Optional[str] = None
    tax_amount: Decimal = Field(default=0, ge=0)
    total_line_amount: Decimal = Field(default=0, ge=0)


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemResponse(OrderItemBase):
    id: UUID
    tenant_id: Optional[UUID] = None
    order_id: UUID
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    order_number: str
    customer_id: Optional[UUID] = None
    status: str = 'pending'
    expected_delivery_date: Optional[datetime] = None
    subtotal: Decimal = Field(default=0, ge=0)
    discount_total: Decimal = Field(default=0, ge=0)
    tax_total: Decimal = Field(default=0, ge=0)
    grand_total: Decimal = Field(default=0, ge=0)
    notes: Optional[str] = None


class OrderCreate(OrderBase):
    items: List[OrderItemCreate] = []


class OrderUpdate(BaseModel):
    customer_id: Optional[UUID] = None
    status: Optional[str] = None
    expected_delivery_date: Optional[datetime] = None
    subtotal: Optional[Decimal] = Field(default=None, ge=0)
    discount_total: Optional[Decimal] = Field(default=None, ge=0)
    tax_total: Optional[Decimal] = Field(default=None, ge=0)
    grand_total: Optional[Decimal] = Field(default=None, ge=0)
    notes: Optional[str] = None


class OrderResponse(OrderBase):
    id: UUID
    tenant_id: Optional[UUID] = None
    order_date: Optional[datetime] = None
    created_by: Optional[UUID] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# POS Terminal Schemas
class POSTerminalBase(BaseModel):
    name: str
    terminal_code: Optional[str] = None
    location: Optional[str] = None
    is_active: bool = True


class POSTerminalCreate(POSTerminalBase):
    pass


class POSTerminalUpdate(BaseModel):
    name: Optional[str] = None
    terminal_code: Optional[str] = None
    location: Optional[str] = None
    is_active: Optional[bool] = None


class POSTerminalResponse(POSTerminalBase):
    id: UUID
    tenant_id: Optional[UUID] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# POS Shift Schemas
class POSShiftBase(BaseModel):
    pos_terminal_id: UUID
    opening_cash: Decimal = Field(default=0, ge=0)
    expected_cash: Decimal = Field(default=0, ge=0)
    actual_cash: Decimal = Field(default=0, ge=0)
    status: str = 'open'
    notes: Optional[str] = None


class POSShiftOpen(BaseModel):
    pos_terminal_id: UUID
    opening_cash: Decimal = Field(ge=0)


class POSShiftClose(BaseModel):
    actual_cash: Decimal = Field(ge=0)
    notes: Optional[str] = None


class POSShiftResponse(POSShiftBase):
    id: UUID
    tenant_id: Optional[UUID] = None
    opened_by: Optional[UUID] = None
    opened_at: Optional[datetime] = None
    closed_by: Optional[UUID] = None
    closed_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# POS Shift Transaction Schemas
class POSShiftTransactionBase(BaseModel):
    shift_id: UUID
    invoice_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    transaction_type: str
    amount: Decimal = Field(ge=0)
    reference_number: Optional[str] = None


class POSShiftTransactionCreate(POSShiftTransactionBase):
    pass


class POSShiftTransactionResponse(POSShiftTransactionBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
