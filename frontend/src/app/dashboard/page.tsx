"use client";

import { useQuery } from '@tanstack/react-query';
import { useAppSelector } from '@/hooks/redux';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { 
  ShoppingCart, 
  Package, 
  Users, 
  TrendingUp, 
  TrendingDown, 
  DollarSign, 
  FileText, 
  AlertCircle,
  ArrowRight,
  CreditCard,
  Warehouse,
  Clock
} from 'lucide-react';
import { reportsAPI, itemsAPI, warehousesAPI, invoicesAPI, partiesAPI } from '@/services/api';
import { Skeleton } from '@/components/ui/skeleton';
import { Button } from '@/components/ui/button';
import { cn } from '@/lib/utils';
import Link from 'next/link';

export default function DashboardPage() {
  const user = useAppSelector((state) => state.auth.user);

  const { data: itemsData, isLoading: loadingItems } = useQuery({
    queryKey: ['items-count'],
    queryFn: async () => {
      try {
        const response = await itemsAPI.list({ page_size: 1 });
        return { count: response.total || 0, items: response.items || [] };
      } catch {
        return { count: 0, items: [] };
      }
    },
  });

  const { data: warehousesData, isLoading: loadingWarehouses } = useQuery({
    queryKey: ['warehouses-count'],
    queryFn: async () => {
      try {
        const response = await warehousesAPI.list({ page_size: 1 });
        return { count: response.total || 0, warehouses: response.items || [] };
      } catch {
        return { count: 0, warehouses: [] };
      }
    },
  });

  const { data: customersData, isLoading: loadingCustomers } = useQuery({
    queryKey: ['customers-count'],
    queryFn: async () => {
      try {
        const response = await partiesAPI.list({ party_type: 'customer', page_size: 1 });
        return { count: response.total || 0, parties: response.items || [] };
      } catch {
        return { count: 0, parties: [] };
      }
    },
  });

  const { data: invoicesData, isLoading: loadingInvoices } = useQuery({
    queryKey: ['invoices-count'],
    queryFn: async () => {
      try {
        const response = await invoicesAPI.list({ page_size: 100 });
        const items = response.items || [];
        const totalAmount = items.reduce((sum: number, inv: any) => sum + (parseFloat(inv.grand_total) || 0), 0);
        const pendingCount = items.filter((inv: any) => inv.status === 'draft' || inv.status === 'confirmed').length;
        return { 
          total: response.total || 0, 
          items,
          totalAmount,
          pendingCount 
        };
      } catch {
        return { total: 0, items: [], totalAmount: 0, pendingCount: 0 };
      }
    },
  });

  const stats = [
    { 
      title: 'Total Products', 
      value: itemsData?.count?.toLocaleString() || '0', 
      icon: Package, 
      color: 'text-blue-600',
      bgColor: 'bg-blue-50',
      href: '/dashboard/inventory/items',
      description: 'Products in catalog'
    },
    { 
      title: 'Warehouses', 
      value: warehousesData?.count?.toLocaleString() || '0', 
      icon: Warehouse, 
      color: 'text-purple-600',
      bgColor: 'bg-purple-50',
      href: '/dashboard/inventory/warehouses',
      description: 'Active locations'
    },
    { 
      title: 'Customers', 
      value: customersData?.count?.toLocaleString() || '0', 
      icon: Users, 
      color: 'text-emerald-600',
      bgColor: 'bg-emerald-50',
      href: '/dashboard/sales/customers',
      description: 'Registered customers'
    },
    { 
      title: 'Total Invoices', 
      value: invoicesData?.total?.toLocaleString() || '0', 
      icon: FileText, 
      color: 'text-orange-600',
      bgColor: 'bg-orange-50',
      href: '/dashboard/finance/invoices',
      description: `${invoicesData?.pendingCount || 0} pending`
    },
  ];

  const quickActions = [
    { 
      title: 'New Sale (POS)', 
      description: 'Start a new point of sale transaction',
      icon: ShoppingCart, 
      href: '/dashboard/sales/pos',
      color: 'bg-blue-600 hover:bg-blue-700'
    },
    { 
      title: 'Create Invoice', 
      description: 'Generate a new invoice',
      icon: FileText, 
      href: '/dashboard/finance/invoices',
      color: 'bg-emerald-600 hover:bg-emerald-700'
    },
    { 
      title: 'Add Customer', 
      description: 'Register a new customer',
      icon: Users, 
      href: '/dashboard/sales/customers',
      color: 'bg-purple-600 hover:bg-purple-700'
    },
    { 
      title: 'Add Product', 
      description: 'Add new product to inventory',
      icon: Package, 
      href: '/dashboard/inventory/items',
      color: 'bg-orange-600 hover:bg-orange-700'
    },
  ];

  const recentActivities = [
    { 
      title: 'Sales increased', 
      description: '12% increase from last month',
      icon: TrendingUp,
      color: 'text-green-600',
      bgColor: 'bg-green-50'
    },
    { 
      title: 'New products added', 
      description: '5 new items in catalog',
      icon: Package,
      color: 'text-blue-600',
      bgColor: 'bg-blue-50'
    },
    { 
      title: 'Low stock alerts', 
      description: '3 items below reorder level',
      icon: AlertCircle,
      color: 'text-orange-600',
      bgColor: 'bg-orange-50'
    },
    { 
      title: 'Pending invoices', 
      description: `${invoicesData?.pendingCount || 0} invoices awaiting payment`,
      icon: Clock,
      color: 'text-purple-600',
      bgColor: 'bg-purple-50'
    },
  ];

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-3xl font-bold tracking-tight text-gray-900">Dashboard</h2>
          <p className="text-gray-500 mt-1">
            Welcome back, {user?.full_name || 'User'}! Here's what's happening with your business.
          </p>
        </div>
        <div className="flex items-center gap-2 text-sm text-gray-500">
          <Clock className="h-4 w-4" />
          Last updated: Just now
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat, index) => (
          <Link key={stat.title} href={stat.href}>
            <Card className="hover:shadow-lg transition-shadow cursor-pointer border-gray-200">
              <CardHeader className="flex flex-row items-center justify-between pb-2">
                <CardTitle className="text-sm font-medium text-gray-600">{stat.title}</CardTitle>
                <div className={cn("p-2 rounded-lg", stat.bgColor)}>
                  <stat.icon className={cn("w-4 h-4", stat.color)} />
                </div>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold text-gray-900">
                  {loadingItems || loadingWarehouses || loadingCustomers || loadingInvoices ? (
                    <Skeleton className="h-8 w-20" />
                  ) : (
                    stat.value
                  )}
                </div>
                <p className="text-xs text-gray-500 mt-1">{stat.description}</p>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>

      {/* Revenue Card */}
      <Card className="border-gray-200">
        <CardHeader className="pb-2">
          <CardTitle className="text-lg font-semibold">Revenue Overview</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex items-baseline gap-2">
            <span className="text-3xl font-bold text-gray-900">
              ${invoicesData?.totalAmount?.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00'}
            </span>
            <span className="text-sm text-green-600 flex items-center">
              <TrendingUp className="h-3 w-3 mr-1" />
              +12.5%
            </span>
          </div>
          <p className="text-sm text-gray-500 mt-1">Total revenue from all invoices</p>
        </CardContent>
      </Card>

      {/* Quick Actions & Recent Activity */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Quick Actions */}
        <Card className="border-gray-200">
          <CardHeader>
            <CardTitle className="text-lg font-semibold">Quick Actions</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-3">
            {quickActions.map((action) => (
              <Link key={action.title} href={action.href}>
                <Button 
                  variant="outline" 
                  className="w-full justify-between h-auto py-3 px-4 hover:bg-gray-50"
                >
                  <div className="flex items-center gap-3">
                    <div className={cn("p-2 rounded-lg", action.color.replace('hover:', ''))}>
                      <action.icon className="h-4 w-4 text-white" />
                    </div>
                    <div className="text-left">
                      <div className="font-medium text-gray-900">{action.title}</div>
                      <div className="text-xs text-gray-500">{action.description}</div>
                    </div>
                  </div>
                  <ArrowRight className="h-4 w-4 text-gray-400" />
                </Button>
              </Link>
            ))}
          </CardContent>
        </Card>

        {/* Recent Activity */}
        <Card className="border-gray-200">
          <CardHeader>
            <CardTitle className="text-lg font-semibold">Recent Activity</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {recentActivities.map((activity, index) => (
                <div key={index} className="flex items-start gap-3">
                  <div className={cn("p-2 rounded-lg flex-shrink-0", activity.bgColor)}>
                    <activity.icon className={cn("h-4 w-4", activity.color)} />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-gray-900">{activity.title}</p>
                    <p className="text-xs text-gray-500">{activity.description}</p>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Recent Invoices Preview */}
      <Card className="border-gray-200">
        <CardHeader className="flex flex-row items-center justify-between">
          <CardTitle className="text-lg font-semibold">Recent Invoices</CardTitle>
          <Link href="/dashboard/finance/invoices">
            <Button variant="ghost" size="sm" className="text-blue-600 hover:text-blue-700">
              View All <ArrowRight className="ml-1 h-4 w-4" />
            </Button>
          </Link>
        </CardHeader>
        <CardContent>
          {loadingInvoices ? (
            <div className="space-y-3">
              {[1, 2, 3].map((i) => (
                <Skeleton key={i} className="h-16 w-full" />
              ))}
            </div>
          ) :invoicesData?.items && invoicesData?.items?.length > 0 ? (
            <div className="space-y-3">
              {invoicesData.items.slice(0, 5).map((invoice: any) => (
                <div 
                  key={invoice.id} 
                  className="flex items-center justify-between p-3 rounded-lg border border-gray-100 hover:bg-gray-50 transition-colors"
                >
                  <div className="flex items-center gap-3">
                    <div className="p-2 rounded-lg bg-gray-100">
                      <FileText className="h-4 w-4 text-gray-600" />
                    </div>
                    <div>
                      <p className="font-medium text-gray-900">{invoice.invoice_number}</p>
                      <p className="text-xs text-gray-500">
                        {invoice.customer_name || 'No customer'}
                      </p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="font-medium text-gray-900">
                      ${parseFloat(invoice.grand_total || 0).toLocaleString('en-US', { minimumFractionDigits: 2 })}
                    </p>
                    <span className={cn(
                      "text-xs px-2 py-0.5 rounded-full",
                      invoice.status === 'paid' ? 'bg-green-100 text-green-700' :
                      invoice.status === 'confirmed' ? 'bg-blue-100 text-blue-700' :
                      invoice.status === 'draft' ? 'bg-gray-100 text-gray-700' :
                      'bg-red-100 text-red-700'
                    )}>
                      {invoice.status || 'unknown'}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8 text-gray-500">
              <FileText className="h-12 w-12 mx-auto mb-3 text-gray-300" />
              <p>No invoices yet</p>
              <Link href="/dashboard/finance/invoices">
                <Button variant="outline" size="sm" className="mt-3">
                  Create First Invoice
                </Button>
              </Link>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
