'use client';

import { useState, useEffect } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import apiClient from '@/services/api/client';
import { toast } from 'sonner';
import { LayoutDashboard, TrendingUp, Package, Users, Receipt } from 'lucide-react';
import { format } from 'date-fns';

export default function DashboardPage() {
  const [salesData, setSalesData] = useState<any[]>([]);
  const [inventoryData, setInventoryData] = useState<any[]>([]);

  const fetchReports = async () => {
    try {
      const [salesRes, invRes] = await Promise.all([
        apiClient.get('/reports/daily-sales'),
        apiClient.get('/reports/inventory-balance'),
      ]);
      setSalesData(salesRes.data);
      setInventoryData(invRes.data);
    } catch (error) {
      toast.error('Failed to fetch dashboard reports');
    }
  };

  useEffect(() => {
    fetchReports();
  }, []);

  const totalSales = salesData.reduce((sum, row) => sum + row.total_sales, 0);
  const totalInvoices = salesData.reduce((sum, row) => sum + row.invoice_count, 0);

  return (
    <div className="space-y-8">
      <div className="flex items-center space-x-2">
        <LayoutDashboard className="h-10 w-10 text-slate-800" />
        <h1 className="text-4xl font-black text-slate-900">Multi-Tenant Dashboard</h1>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <Card className="bg-gradient-to-br from-slate-900 to-slate-800 text-white shadow-xl hover:scale-105 transition-transform">
          <CardHeader className="flex flex-row items-center justify-between pb-2 space-y-0">
            <CardTitle className="text-sm font-medium">Total Sales (MTD)</CardTitle>
            <TrendingUp className="h-4 w-4 opacity-75" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">${totalSales.toFixed(2)}</div>
            <p className="text-xs opacity-75 mt-1">+12.5% from last month</p>
          </CardContent>
        </Card>
        <Card className="shadow-lg hover:border-slate-300 transition-colors">
          <CardHeader className="flex flex-row items-center justify-between pb-2 space-y-0 text-slate-600">
            <CardTitle className="text-sm font-medium text-slate-800">Invoices</CardTitle>
            <Receipt className="h-4 w-4" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-900">{totalInvoices}</div>
            <p className="text-xs text-gray-500 mt-1">Processed in the last 30 days</p>
          </CardContent>
        </Card>
        <Card className="shadow-lg hover:border-slate-300 transition-colors">
          <CardHeader className="flex flex-row items-center justify-between pb-2 space-y-0 text-slate-600">
            <CardTitle className="text-sm font-medium text-slate-800">Stock Items</CardTitle>
            <Package className="h-4 w-4" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-900">{inventoryData.length}</div>
            <p className="text-xs text-gray-500 mt-1">Items across all warehouses</p>
          </CardContent>
        </Card>
        <Card className="shadow-lg hover:border-slate-300 transition-colors">
          <CardHeader className="flex flex-row items-center justify-between pb-2 space-y-0 text-slate-600">
            <CardTitle className="text-sm font-medium text-slate-800">Active Users</CardTitle>
            <Users className="h-4 w-4" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-900">12</div>
            <p className="text-xs text-gray-500 mt-1">Online now</p>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <Card className="shadow-xl">
          <CardHeader><CardTitle className="flex items-center"><TrendingUp className="mr-2 h-5 w-5" /> Sales Performance</CardTitle></CardHeader>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Date</TableHead>
                  <TableHead className="text-right">Sales</TableHead>
                  <TableHead className="text-right">Invoices</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {salesData.map((row) => (
                  <TableRow key={row.date}>
                    <TableCell className="font-medium">{format(new Date(row.date), 'MMM dd, yyyy')}</TableCell>
                    <TableCell className="text-right font-bold text-green-600">${row.total_sales.toFixed(2)}</TableCell>
                    <TableCell className="text-right">{row.invoice_count}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>

        <Card className="shadow-xl">
          <CardHeader><CardTitle className="flex items-center"><Package className="mr-2 h-5 w-5" /> Critical Inventory</CardTitle></CardHeader>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Item ID</TableHead>
                  <TableHead>Warehouse</TableHead>
                  <TableHead className="text-right">Current Stock</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {inventoryData.map((row, idx) => (
                  <TableRow key={idx}>
                    <TableCell className="text-xs font-mono">{row.item_id.slice(0, 8)}</TableCell>
                    <TableCell className="text-xs">{row.warehouse_id.slice(0, 8)}</TableCell>
                    <TableCell className={`text-right font-black ${row.balance < 10 ? 'text-red-600 animate-pulse' : 'text-slate-800'}`}>
                      {row.balance}
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
