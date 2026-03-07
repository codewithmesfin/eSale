"use client";
import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import api from '@/services/api/axios';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { FileText, Eye, MoreHorizontal } from 'lucide-react';
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from '@/components/ui/dropdown-menu';
import { Skeleton } from '@/components/ui/skeleton';
import { format } from 'date-fns';

export default function InvoicesPage() {
  const { data: invoices, isLoading } = useQuery({ queryKey: ['invoices'], queryFn: async () => (await api.get('/invoices')).data });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-3xl font-bold tracking-tight">Invoices</h2>
        <Button className="gap-2"><FileText className="h-4 w-4" /> Create Invoice</Button>
      </div>
      <div className="border rounded-lg bg-white overflow-hidden">
        <Table>
          <TableHeader><TableRow><TableHead>Invoice #</TableHead><TableHead>Date</TableHead><TableHead>Amount</TableHead><TableHead>Status</TableHead><TableHead className="text-right">Actions</TableHead></TableRow></TableHeader>
          <TableBody>
            {isLoading ? Array.from({ length: 3 }).map((_, i) => <TableRow key={i}><TableCell><Skeleton className="h-4 w-24" /></TableCell><TableCell><Skeleton className="h-4 w-24" /></TableCell><TableCell><Skeleton className="h-4 w-16" /></TableCell><TableCell><Skeleton className="h-4 w-16" /></TableCell><TableCell className="text-right"><Skeleton className="h-8 w-8 ml-auto" /></TableCell></TableRow>) : invoices?.map((inv: any) => (
              <TableRow key={inv.id}>
                <TableCell className="font-mono text-xs font-bold text-blue-600">{inv.document_number || `INV-${inv.id.slice(0,8)}`}</TableCell>
                <TableCell>{format(new Date(inv.created_at), 'yyyy-MM-dd')}</TableCell>
                <TableCell className="font-bold">${inv.total_value?.toFixed(2)}</TableCell>
                <TableCell><Badge variant="outline">{inv.status}</Badge></TableCell>
                <TableCell className="text-right"><DropdownMenu><DropdownMenuTrigger><Button variant="ghost" size="icon"><MoreHorizontal className="h-4 w-4" /></Button></DropdownMenuTrigger><DropdownMenuContent align="end"><DropdownMenuItem><Eye className="h-4 w-4 mr-2" /> View</DropdownMenuItem></DropdownMenuContent></DropdownMenu></TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </div>
    </div>
  );
}
