'use client';
import { useAppDispatch, useAppSelector } from '@/hooks/redux';
import { toggleSidebar } from '@/store/slices/uiSlice';
import { LayoutDashboard, Users, Box, ShoppingCart, Settings, Menu, LogOut, ChevronLeft, Building2, Store, CreditCard, Receipt, FileText, PackageSearch, UserCheck, ShieldCheck, Warehouse, Layers } from 'lucide-react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';
import { Button } from '@/components/ui/button';
import { Avatar, AvatarFallback } from '@/components/ui/avatar';
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu';
import { logout } from '@/store/slices/authSlice';
import { ScrollArea } from '@/components/ui/scroll-area';

const navigation = [
  { name: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
  { name: 'Inventory', icon: Box, children: [
    { name: 'Items', href: '/dashboard/inventory/items', icon: Layers },
    { name: 'Warehouses', href: '/dashboard/inventory/warehouses', icon: Warehouse },
    { name: 'Stock Ledger', href: '/dashboard/inventory/stock-ledger', icon: PackageSearch },
  ]},
  { name: 'Sales & POS', icon: ShoppingCart, children: [
    { name: 'POS', href: '/dashboard/sales/pos', icon: Store },
    { name: 'Orders', href: '/dashboard/sales/orders', icon: Receipt },
    { name: 'Shifts', href: '/dashboard/sales/shifts', icon: CreditCard },
    { name: 'Customers', href: '/dashboard/sales/customers', icon: Users },
  ]},
  { name: 'Finance', icon: CreditCard, children: [
    { name: 'Invoices', href: '/dashboard/finance/invoices', icon: FileText },
    { name: 'Payments', href: '/dashboard/finance/payments', icon: CreditCard },
    { name: 'Notes', href: '/dashboard/finance/notes', icon: FileText },
  ]},
  { name: 'Administration', icon: ShieldCheck, children: [
    { name: 'Users', href: '/dashboard/admin/users', icon: Users },
    { name: 'Roles', href: '/dashboard/admin/roles', icon: UserCheck },
    { name: 'Companies', href: '/dashboard/admin/companies', icon: Building2 },
    { name: 'Settings', href: '/dashboard/admin/settings', icon: Settings },
  ]},
];

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const dispatch = useAppDispatch();
  const sidebarOpen = useAppSelector((state) => state.ui.sidebarOpen);
  const user = useAppSelector((state) => state.auth.user);
  const pathname = usePathname();
  const handleLogout = () => dispatch(logout());

  return (
    <div className="flex h-screen bg-gray-50 overflow-hidden">
      <div className={cn("bg-white border-r transition-all duration-300 flex flex-col z-20", sidebarOpen ? "w-64" : "w-16")}>
        <div className="h-16 flex items-center justify-between px-4 border-b">
          <div className={cn("flex items-center gap-2 font-bold text-blue-600 truncate", !sidebarOpen && "hidden")}>
            <ShoppingCart className="w-8 h-8" /><span className="text-xl">eSales</span>
          </div>
          {!sidebarOpen && <ShoppingCart className="w-8 h-8 text-blue-600 mx-auto" />}
          <Button variant="ghost" size="icon" onClick={() => dispatch(toggleSidebar())}>
            {sidebarOpen ? <ChevronLeft className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
          </Button>
        </div>
        <ScrollArea className="flex-1 overflow-y-auto">
          <nav className="p-2 space-y-1">
            {navigation.map((item) => (
              <div key={item.name} className="space-y-1">
                {item.href ? (
                  <Link href={item.href} className={cn("flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors", pathname === item.href ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100")}>
                    <item.icon className="h-5 w-5 flex-shrink-0" />{sidebarOpen && <span>{item.name}</span>}
                  </Link>
                ) : (
                  <>
                    <div className={cn("flex items-center gap-3 px-3 py-2 text-sm font-semibold text-gray-400 uppercase tracking-wider", !sidebarOpen && "justify-center")}>
                       <item.icon className="h-5 w-5 flex-shrink-0" />{sidebarOpen && <span>{item.name}</span>}
                    </div>
                    {sidebarOpen && item.children?.map((child) => (
                      <Link key={child.name} href={child.href} className={cn("flex items-center gap-3 pl-10 pr-3 py-2 rounded-md text-sm font-medium transition-colors", pathname === child.href ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100")}>
                        <span>{child.name}</span>
                      </Link>
                    ))}
                  </>
                )}
              </div>
            ))}
          </nav>
        </ScrollArea>
      </div>
      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
        <header className="h-16 bg-white border-b flex items-center justify-between px-8 z-10">
          <h1 className="text-xl font-semibold text-gray-800">System Dashboard</h1>
          <div className="flex items-center gap-4">
            <div className="flex flex-col items-end mr-2">
               <span className="text-sm font-medium text-gray-700">{user?.full_name || 'User'}</span>
               <span className="text-xs text-gray-500">Tenant</span>
            </div>
            <DropdownMenu>
              <DropdownMenuTrigger><Button variant="ghost" className="relative h-10 w-10 rounded-full"><Avatar><AvatarFallback>{user?.full_name?.[0] || 'U'}</AvatarFallback></Avatar></Button></DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-56">
                <DropdownMenuLabel>My Account</DropdownMenuLabel>
                <DropdownMenuSeparator />
                <DropdownMenuItem><Link href="/profile">Profile</Link></DropdownMenuItem>
                <DropdownMenuItem onClick={handleLogout} className="text-red-600">Logout</DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </header>
        <main className="flex-1 overflow-y-auto p-8">{children}</main>
      </div>
    </div>
  );
}
