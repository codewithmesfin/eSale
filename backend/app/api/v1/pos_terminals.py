from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List
from datetime import datetime

from app.db.session import get_db
from app.db.models.pos import POSTerminal
from app.db.models.user import User
from app.schemas.pos import POSTerminalCreate, POSTerminalUpdate, POSTerminalResponse
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=POSTerminalResponse)
async def create_terminal(
    payload: POSTerminalCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new POS terminal"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    terminal = POSTerminal(
        id=uuid4(),
        tenant_id=tenant_id,
        name=payload.name,
        terminal_code=payload.terminal_code,
        location=payload.location,
        is_active=payload.is_active
    )
    db.add(terminal)
    await db.commit()
    await db.refresh(terminal)
    return terminal


@router.get('/', response_model=List[POSTerminalResponse])
async def list_terminals(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all POS terminals"""
    stmt = select(POSTerminal).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{terminal_id}', response_model=POSTerminalResponse)
async def get_terminal(
    terminal_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific POS terminal"""
    stmt = select(POSTerminal).where(POSTerminal.id == terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    if not terminal:
        raise HTTPException(status_code=404, detail="Terminal not found")
    return terminal


@router.put('/{terminal_id}', response_model=POSTerminalResponse)
async def update_terminal(
    terminal_id: uuid4,
    payload: POSTerminalUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a POS terminal"""
    stmt = select(POSTerminal).where(POSTerminal.id == terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    if not terminal:
        raise HTTPException(status_code=404, detail="Terminal not found")
    
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(terminal, field, value)
    
    await db.commit()
    await db.refresh(terminal)
    return terminal


@router.delete('/{terminal_id}')
async def delete_terminal(
    terminal_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a POS terminal"""
    stmt = select(POSTerminal).where(POSTerminal.id == terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    if not terminal:
        raise HTTPException(status_code=404, detail="Terminal not found")
    
    await db.delete(terminal)
    await db.commit()
    return {"message": "Terminal deleted successfully"}
