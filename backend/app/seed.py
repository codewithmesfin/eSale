"""
Database seed script - creates default super-admin account
Run with: python -m app.seed
"""
import asyncio
from uuid import uuid4
from app.db.session import AsyncSessionLocal
from app.db.models import Base, Tenant, User, Role, Permission, RolePermission, TenantUser
from app.core.security import get_password_hash


async def seed_database():
    """Seed the database with default super-admin user"""
    print("Starting database seed...")
    
    # First create all tables
    from app.db.session import async_engine
    from app.db.models import Base
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Created database tables")
    
    async with AsyncSessionLocal() as session:
        try:
            # Create default tenant
            tenant_id = uuid4()
            tenant = Tenant(
                id=tenant_id,
                name="Default Tenant",
                legal_name="Default Tenant LLC",
                tin="1234567890",
                country="ETB",
                currency="ETB",
                status=True
            )
            session.add(tenant)
            await session.flush()
            print(f"Created tenant: {tenant.name} (id: {tenant_id})")
            
            # Create default super-admin user
            admin_id = uuid4()
            admin_user = User(
                id=admin_id,
                tenant_id=tenant_id,
                email="admin@esales.com",
                password_hash=get_password_hash("admin123"),
                first_name="Super",
                last_name="Admin",
                is_active=True,
                is_super_admin=True
            )
            session.add(admin_user)
            await session.flush()
            print(f"Created user: {admin_user.email} (id: {admin_id})")
            
            # Create default admin role
            admin_role_id = uuid4()
            admin_role = Role(
                id=admin_role_id,
                tenant_id=tenant_id,
                name="Administrator",
                description="Full system access",
                is_system=True
            )
            session.add(admin_role)
            await session.flush()
            print(f"Created role: {admin_role.name} (id: {admin_role_id})")
            
            # Link user to tenant with admin role
            tenant_user = TenantUser(
                id=uuid4(),
                tenant_id=tenant_id,
                user_id=admin_id,
                role_id=admin_role_id,
                status=True
            )
            session.add(tenant_user)
            await session.flush()
            print("Linked user to tenant with admin role")
            
            await session.commit()
            print("\n✅ Seed completed successfully!")
            print("Login credentials:")
            print("  Email: admin@esales.com")
            print("  Password: admin123")
            
        except Exception as e:
            await session.rollback()
            print(f"❌ Error seeding database: {e}")
            raise


if __name__ == "__main__":
    asyncio.run(seed_database())
