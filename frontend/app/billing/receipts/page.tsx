'use client';

import { useState, useEffect } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import apiClient from '@/services/api/client';
import { toast } from 'sonner';
import { FileCheck, FileMinus, FilePlus } from 'lucide-react';

export default function ReceiptsPage() {
  const [salesReceipts, setSalesReceipts] = useState<any[]>([]);
  const [creditNotes, setCreditNotes] = useState<any[]>([]);
  const [debitNotes, setDebitNotes] = useState<any[]>([]);

  const fetchData = async () => {
    try {
      const [sr, cn, dn] = await Promise.all([
        apiClient.get('/receipts/'),
        apiClient.get('/credit-notes/'),
        apiClient.get('/debit-notes/'),
      ]);
      setSalesReceipts(sr.data);
      setCreditNotes(cn.data);
      setDebitNotes(dn.data);
    } catch (error) {
      toast.error('Failed to fetch records');
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Financial Receipts & Notes</h1>
      <Tabs defaultValue="sales">
        <TabsList className="grid w-full grid-cols-3">
          <TabsTrigger value="sales"><FileCheck className="mr-2 h-4 w-4" /> Sales Receipts</TabsTrigger>
          <TabsTrigger value="credit"><FileMinus className="mr-2 h-4 w-4 text-red-600" /> Credit Notes</TabsTrigger>
          <TabsTrigger value="debit"><FilePlus className="mr-2 h-4 w-4 text-green-600" /> Debit Notes</TabsTrigger>
        </TabsList>
        <TabsContent value="sales">
          <Card>
            <CardHeader><CardTitle>Sales Receipts History</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Receipt #</TableHead>
                    <TableHead className="text-right">Collected Amount</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {salesReceipts.map((sr) => (
                    <TableRow key={sr.id}>
                      <TableCell className="font-mono">{sr.receipt_number}</TableCell>
                      <TableCell className="text-right font-bold text-green-600">${sr.collected_amount.toFixed(2)}</TableCell>
                    </TableRow>
                  ))}
                  {salesReceipts.length === 0 && (
                    <TableRow><TableCell colSpan={2} className="text-center py-8 italic text-gray-500">No receipts found</TableCell></TableRow>
                  )}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="credit">
          <Card>
            <CardHeader><CardTitle>Credit Notes</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Invoice Reference</TableHead>
                    <TableHead>Reason</TableHead>
                    <TableHead className="text-right">Amount</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {creditNotes.map((cn) => (
                    <TableRow key={cn.id}>
                      <TableCell className="font-mono">{cn.invoice_id.slice(0, 8)}</TableCell>
                      <TableCell>{cn.reason || 'Returns'}</TableCell>
                      <TableCell className="text-right text-red-600">-${cn.amount.toFixed(2)}</TableCell>
                    </TableRow>
                  ))}
                  {creditNotes.length === 0 && (
                    <TableRow><TableCell colSpan={3} className="text-center py-8 italic text-gray-500">No credit notes found</TableCell></TableRow>
                  )}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="debit">
          <Card>
            <CardHeader><CardTitle>Debit Notes</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Invoice Reference</TableHead>
                    <TableHead>Reason</TableHead>
                    <TableHead className="text-right">Amount</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {debitNotes.map((dn) => (
                    <TableRow key={dn.id}>
                      <TableCell className="font-mono">{dn.invoice_id.slice(0, 8)}</TableCell>
                      <TableCell>{dn.reason || 'Adjustments'}</TableCell>
                      <TableCell className="text-right text-green-600">+${dn.amount.toFixed(2)}</TableCell>
                    </TableRow>
                  ))}
                  {debitNotes.length === 0 && (
                    <TableRow><TableCell colSpan={3} className="text-center py-8 italic text-gray-500">No debit notes found</TableCell></TableRow>
                  )}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
