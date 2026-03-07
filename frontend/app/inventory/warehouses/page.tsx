'use client';

import { useState, useEffect } from 'react';
import { Warehouse } from '@/types';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { toast } from 'sonner';
import { Warehouse as WarehouseIcon, History } from 'lucide-react';

export default function WarehousesPage() {
  const [warehouses, setWarehouses] = useState<Warehouse[]>([]);
  const [inventory, setInventory] = useState<any[]>([]);

  const fetchWarehouses = async () => {
    try {
      const res = await apiClient.get('/warehouses/');
      setWarehouses(res.data);
    } catch (error) {
      toast.error('Failed to fetch warehouses');
    }
  };

  const fetchInventory = async () => {
    try {
      const res = await apiClient.get('/reports/inventory-balance');
      setInventory(res.data);
    } catch (error) {
      toast.error('Failed to fetch inventory balance');
    }
  };

  useEffect(() => {
    fetchWarehouses();
    fetchInventory();
  }, []);

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Warehouses & Inventory Ledger</h1>
      <Tabs defaultValue="list">
        <TabsList className="grid w-[400px] grid-cols-2">
          <TabsTrigger value="list"><WarehouseIcon className="mr-2 h-4 w-4" /> Warehouses</TabsTrigger>
          <TabsTrigger value="ledger"><History className="mr-2 h-4 w-4" /> Stock Balance</TabsTrigger>
        </TabsList>
        <TabsContent value="list">
          <Card>
            <CardHeader><CardTitle>Existing Warehouses</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Code</TableHead>
                    <TableHead>Name</TableHead>
                    <TableHead>Location</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {warehouses.map((wh) => (
                    <TableRow key={wh.id}>
                      <TableCell className="font-mono">{wh.code || '-'}</TableCell>
                      <TableCell className="font-medium">{wh.name}</TableCell>
                      <TableCell>{wh.location || '-'}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="ledger">
          <Card>
            <CardHeader><CardTitle>Current Inventory Balance</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Item</TableHead>
                    <TableHead>Warehouse</TableHead>
                    <TableHead className="text-right">Qty In</TableHead>
                    <TableHead className="text-right">Qty Out</TableHead>
                    <TableHead className="text-right">Balance</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {inventory.map((row, idx) => (
                    <TableRow key={idx}>
                      <TableCell className="font-medium">Item {row.item_id.slice(0, 8)}</TableCell>
                      <TableCell>WH {row.warehouse_id.slice(0, 8)}</TableCell>
                      <TableCell className="text-right">{row.total_in}</TableCell>
                      <TableCell className="text-right text-red-600">{row.total_out}</TableCell>
                      <TableCell className="text-right font-bold">{row.balance}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
