'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';
import {
  LayoutDashboard,
  Users,
  Settings,
  Package,
  Warehouse,
  ShoppingCart,
  Monitor,
  Receipt,
  FileText,
  ShieldCheck,
  History
} from 'lucide-react';

const menuItems = [
  { name: 'Dashboard', icon: LayoutDashboard, href: '/dashboard' },
  { name: 'POS', icon: Monitor, href: '/pos' },
  { name: 'Restaurant', icon: Users, href: '/restaurant' },
  { name: 'Orders', icon: ShoppingCart, href: '/orders' },
  { name: 'Inventory', icon: Package, href: '/inventory/items' },
  { name: 'Warehouses', icon: Warehouse, href: '/inventory/warehouses' },
  { name: 'Billing', icon: Receipt, href: '/billing/invoices' },
  { name: 'Receipts', icon: FileText, href: '/billing/receipts' },
  { name: 'Users', icon: Users, href: '/settings/users' },
  { name: 'RBAC', icon: ShieldCheck, href: '/settings/rbac' },
  { name: 'Audit Logs', icon: History, href: '/audit' },
  { name: 'Settings', icon: Settings, href: '/settings' },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <div className="flex h-screen w-64 flex-col bg-slate-900 text-white shadow-xl">
      <div className="flex h-16 items-center justify-center border-b border-slate-800 text-2xl font-bold">
        eSales
      </div>
      <nav className="flex-1 space-y-1 overflow-y-auto px-2 py-4">
        {menuItems.map((item) => {
          const isActive = pathname.startsWith(item.href);
          return (
            <Link
              key={item.name}
              href={item.href}
              className={cn(
                'group flex items-center rounded-md px-3 py-2 text-sm font-medium transition-colors',
                isActive ? 'bg-slate-800 text-white' : 'text-slate-400 hover:bg-slate-800 hover:text-white'
              )}
            >
              <item.icon className={cn('mr-3 h-5 w-5', isActive ? 'text-white' : 'text-slate-400 group-hover:text-white')} />
              {item.name}
            </Link>
          );
        })}
      </nav>
    </div>
  );
}
