'use client';

import { useState } from 'react';
import { useAppDispatch, useAppSelector } from '@/hooks/redux';
import { toggleSidebar } from '@/store/slices/uiSlice';
import { 
  LayoutDashboard, 
  Package, 
  ShoppingCart, 
  Settings, 
  Menu, 
  LogOut, 
  ChevronLeft, 
  Building2, 
  Store, 
  CreditCard, 
  Receipt, 
  FileText, 
  PackageSearch, 
  UserCheck, 
  ShieldCheck, 
  Warehouse, 
  Layers, 
  ClipboardList, 
  FilePlus, 
  FileMinus, 
  Activity,
  ChevronDown,
  X
} from 'lucide-react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';
import { Button } from '@/components/ui/button';
import { Avatar, AvatarFallback } from '@/components/ui/avatar';
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu';
import { ScrollArea } from '@/components/ui/scroll-area';

interface NavItem {
  name: string;
  href?: string;
  icon: any;
  children?: NavItem[];
}

const navigation: NavItem[] = [
  { name: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
  { 
    name: 'Inventory', 
    icon: Package, 
    children: [
      { name: 'Items', href: '/dashboard/inventory/items', icon: Layers },
      { name: 'Warehouses', href: '/dashboard/inventory/warehouses', icon: Warehouse },
      { name: 'Stock Ledger', href: '/dashboard/inventory/stock-ledger', icon: PackageSearch },
    ]
  },
  { 
    name: 'Sales & POS', 
    icon: ShoppingCart, 
    children: [
      { name: 'POS Terminal', href: '/dashboard/sales/pos', icon: Store },
      { name: 'Orders', href: '/dashboard/sales/orders', icon: Receipt },
      { name: 'Shifts', href: '/dashboard/sales/shifts', icon: CreditCard },
      { name: 'Customers', href: '/dashboard/sales/customers', icon: Building2 },
    ]
  },
  { 
    name: 'Finance', 
    icon: CreditCard, 
    children: [
      { name: 'Invoices', href: '/dashboard/finance/invoices', icon: FileText },
      { name: 'Payments', href: '/dashboard/finance/payments', icon: Receipt },
      { name: 'Tax Codes', href: '/dashboard/finance/tax-codes', icon: Layers },
    ]
  },
  { 
    name: 'Returns', 
    icon: FileMinus, 
    children: [
      { name: 'Credit Notes', href: '/dashboard/returns/credit-notes', icon: FileMinus },
      { name: 'Debit Notes', href: '/dashboard/returns/debit-notes', icon: FilePlus },
      { name: 'Returns', href: '/dashboard/returns/returns', icon: ClipboardList },
    ]
  },
  { 
    name: 'Reports', 
    icon: Activity, 
    href: '/dashboard/reports',
  },
  { 
    name: 'Administration', 
    icon: ShieldCheck, 
    children: [
      { name: 'Users', href: '/dashboard/admin/users', icon: ShoppingCart },
      { name: 'Roles', href: '/dashboard/admin/roles', icon: UserCheck },
      { name: 'Companies', href: '/dashboard/admin/companies', icon: Building2 },
      { name: 'Settings', href: '/dashboard/admin/settings', icon: Settings },
    ]
  },
];

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const dispatch = useAppDispatch();
  const sidebarOpen = useAppSelector((state) => state.ui.sidebarOpen);
  const user = useAppSelector((state) => state.auth.user);
  const pathname = usePathname();
  const [expandedGroups, setExpandedGroups] = useState<string[]>(['Inventory', 'Sales & POS', 'Finance', 'Returns', 'Administration']);

  const toggleGroup = (name: string) => {
    setExpandedGroups(prev => 
      prev.includes(name) ? prev.filter(n => n !== name) : [...prev, name]
    );
  };

  const isActive = (href: string) => pathname === href;

  const getPageTitle = () => {
    // Find the current page title from navigation
    for (const item of navigation) {
      if (item.href === pathname) return item.name;
      if (item.children) {
        const child = item.children.find(c => c.href === pathname);
        if (child) return child.name;
      }
    }
    return 'Dashboard';
  };

  return (
    <div className="flex h-screen bg-gray-50 overflow-hidden">
      {/* Sidebar */}
      <aside 
        className={cn(
          "bg-white border-r border-gray-200 flex flex-col z-30 fixed inset-y-0 left-0 transition-all duration-300",
          sidebarOpen ? "w-64" : "w-0 lg:w-16"
        )}
      >
        {/* Logo */}
        <div className="h-16 flex items-center justify-between px-4 border-b border-gray-200 bg-white">
          <Link href="/dashboard" className={cn("flex items-center gap-2 font-bold text-blue-600", !sidebarOpen && "lg:hidden")}>
            <div className="bg-blue-600 p-1.5 rounded-lg">
              <ShoppingCart className="w-5 h-5 text-white" />
            </div>
            <span className="text-lg">eSales</span>
          </Link>
          {!sidebarOpen && (
            <Link href="/dashboard" className="hidden lg:flex items-center justify-center w-full">
              <div className="bg-blue-600 p-2 rounded-lg">
                <ShoppingCart className="w-5 h-5 text-white" />
              </div>
            </Link>
          )}
          <Button 
            variant="ghost" 
            size="icon" 
            className="h-8 w-8 lg:hidden"
            onClick={() => dispatch(toggleSidebar())}
          >
            <X className="h-4 w-4" />
          </Button>
        </div>

        {/* Navigation */}
        <ScrollArea className="flex-1 overflow-y-auto py-4">
          <nav className="px-2 space-y-1">
            {navigation.map((item) => (
              <div key={item.name}>
                {item.href ? (
                  <Link 
                    href={item.href} 
                    className={cn(
                      "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all",
                      isActive(item.href) 
                        ? "bg-blue-50 text-blue-700" 
                        : "text-gray-600 hover:bg-gray-100 hover:text-gray-900",
                      !sidebarOpen && "lg:justify-center lg:px-2"
                    )}
                  >
                    <item.icon className="h-5 w-5 flex-shrink-0" />
                    {sidebarOpen && <span>{item.name}</span>}
                  </Link>
                ) : (
                  <>
                    <button
                      onClick={() => toggleGroup(item.name)}
                      className={cn(
                        "flex items-center gap-3 w-full px-3 py-2.5 rounded-lg text-sm font-medium text-gray-600 hover:bg-gray-100 transition-all",
                        !sidebarOpen && "lg:justify-center lg:px-2"
                      )}
                    >
                      <item.icon className="h-5 w-5 flex-shrink-0" />
                      {sidebarOpen && (
                        <>
                          <span className="flex-1 text-left">{item.name}</span>
                          <ChevronDown className={cn(
                            "h-4 w-4 transition-transform",
                            expandedGroups.includes(item.name) ? "rotate-180" : ""
                          )} />
                        </>
                      )}
                    </button>
                    {sidebarOpen && expandedGroups.includes(item.name) && item.children && (
                      <div className="ml-4 mt-1 space-y-1">
                        {item.children.map((child) => (
                          <Link
                            key={child.name}
                            href={child.href!}
                            className={cn(
                              "flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all",
                              isActive(child.href!) 
                                ? "bg-blue-50 text-blue-700" 
                                : "text-gray-500 hover:bg-gray-100 hover:text-gray-900"
                            )}
                          >
                            <child.icon className="h-4 w-4 flex-shrink-0" />
                            <span>{child.name}</span>
                          </Link>
                        ))}
                      </div>
                    )}
                  </>
                )}
              </div>
            ))}
          </nav>
        </ScrollArea>

        {/* Sidebar Footer */}
        {sidebarOpen && (
          <div className="p-4 border-t border-gray-200">
            <div className="bg-blue-50 rounded-lg p-4">
              <p className="text-sm font-medium text-blue-900">Need Help?</p>
              <p className="text-xs text-blue-700 mt-1">Check our documentation or contact support.</p>
            </div>
          </div>
        )}
      </aside>

      {/* Mobile Overlay */}
      {sidebarOpen && (
        <div 
          className="fixed inset-0 bg-black/50 z-20 lg:hidden"
          onClick={() => dispatch(toggleSidebar())}
        />
      )}

      {/* Main Content */}
      <div className={cn("flex-1 flex flex-col transition-all duration-300", sidebarOpen ? "lg:ml-64" : "lg:ml-16")}>
        {/* Header */}
        <header className="h-16 bg-white border-b border-gray-200 flex items-center justify-between px-4 lg:px-8 z-10">
          <div className="flex items-center gap-4">
            <Button 
              variant="ghost" 
              size="icon" 
              className="h-9 w-9"
              onClick={() => dispatch(toggleSidebar())}
            >
              {sidebarOpen ? <ChevronLeft className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
            </Button>
            <h1 className="text-lg font-semibold text-gray-800">{getPageTitle()}</h1>
          </div>
          
          <div className="flex items-center gap-3">
            {/* Search */}
            <div className="hidden md:flex items-center">
              <input
                type="text"
                placeholder="Search..."
                className="h-9 w-64 px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* User Menu */}
            <DropdownMenu>
              <DropdownMenuTrigger className="focus:outline-none">
                <Button variant="ghost" className="relative h-10 w-10 rounded-full">
                  <Avatar className="h-10 w-10 border-2 border-blue-100">
                    <AvatarFallback className="bg-blue-50 text-blue-600 font-semibold">
                      {user?.full_name?.[0] || user?.email?.[0] || 'U'}
                    </AvatarFallback>
                  </Avatar>
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-56">
                <DropdownMenuLabel>
                  <div className="flex flex-col space-y-1">
                    <p className="text-sm font-medium">{user?.full_name || 'User'}</p>
                    <p className="text-xs text-gray-500">{user?.email}</p>
                  </div>
                </DropdownMenuLabel>
                <DropdownMenuSeparator />
                <DropdownMenuItem>
                  <Link href="/profile" className="flex items-center w-full">Profile</Link>
                </DropdownMenuItem>
                <DropdownMenuItem>
                  <Link href="/dashboard/admin/settings" className="flex items-center w-full">Settings</Link>
                </DropdownMenuItem>
                <DropdownMenuSeparator />
                <DropdownMenuItem className="text-red-600">
                  <Link href="/login" className="flex items-center w-full">Logout</Link>
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </header>

        {/* Main Content Area */}
        <main className="flex-1 overflow-y-auto p-4 lg:p-8">
          {children}
        </main>
      </div>
    </div>
  );
}
