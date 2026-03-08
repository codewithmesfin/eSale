from sqlalchemy import Column, String, Text, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from app.db.models.base import Base

class ItemTax(Base):
    """Many-to-many relationship between items and tax codes - DOCUMENT.md item_taxes"""
    __tablename__ = 'item_taxes'
    
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='CASCADE'), primary_key=True)
    tax_id = Column(UUID(as_uuid=True), ForeignKey('taxcode.id', ondelete='CASCADE'), primary_key=True)
    is_primary = Column(String(1), default='Y')  # Y or N - primary tax for the item
    
    __table_args__ = (
        UniqueConstraint('item_id', 'tax_id', name='uq_item_tax'),
    )
