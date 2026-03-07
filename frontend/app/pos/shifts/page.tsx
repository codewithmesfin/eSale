'use client';

import { useState, useEffect } from 'react';
import { POSShift, POSTerminal } from '@/types';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';
import { format } from 'date-fns';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import { Power, PowerOff, FileText, LayoutDashboard } from 'lucide-react';

const openShiftSchema = z.object({
  pos_terminal_id: z.string().min(1, 'Please select a terminal'),
  opening_cash: z.number(),
});

const closeShiftSchema = z.object({
  actual_cash: z.number(),
  notes: z.string().optional(),
});

type OpenShiftFormValues = {
  pos_terminal_id: string;
  opening_cash: number;
};

type CloseShiftFormValues = {
  actual_cash: number;
  notes?: string;
};

export default function POSShiftsPage() {
  const [shifts, setShifts] = useState<POSShift[]>([]);
  const [terminals, setTerminals] = useState<POSTerminal[]>([]);
  const [isOpening, setIsOpening] = useState(false);
  const [activeShift, setActiveShift] = useState<POSShift | null>(null);
  const [xReport, setXReport] = useState<any>(null);

  const openForm = useForm<z.infer<typeof openShiftSchema>>({
    resolver: zodResolver(openShiftSchema),
    defaultValues: { pos_terminal_id: '', opening_cash: 0 },
  });

  const closeForm = useForm<z.infer<typeof closeShiftSchema>>({
    resolver: zodResolver(closeShiftSchema),
    defaultValues: { actual_cash: 0, notes: '' },
  });

  const fetchData = async () => {
    try {
      const [shiftRes, termRes] = await Promise.all([
        apiClient.get('/pos-shifts/'),
        apiClient.get('/pos-terminals/'),
      ]);
      setShifts(shiftRes.data);
      setTerminals(termRes.data);
      const open = shiftRes.data.find((s: POSShift) => s.status === 'open');
      setActiveShift(open || null);
    } catch (error) {
      toast.error('Failed to fetch shifts');
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const onOpenSubmit = async (values: z.infer<typeof openShiftSchema>) => {
    try {
      await apiClient.post('/pos-shifts/open', values);
      toast.success('Shift opened successfully');
      fetchData();
      setIsOpening(false);
    } catch (error) {
      toast.error('Failed to open shift');
    }
  };

  const onCloseSubmit = async (values: z.infer<typeof closeShiftSchema>) => {
    if (!activeShift) return;
    try {
      await apiClient.post(`/pos-shifts/${activeShift.id}/close`, values);
      toast.success('Shift closed successfully');
      setActiveShift(null);
      fetchData();
    } catch (error) {
      toast.error('Failed to close shift');
    }
  };

  const generateXReport = async (shiftId: string) => {
    try {
      const res = await apiClient.get(`/reports/x-report/${shiftId}`);
      setXReport(res.data);
    } catch (error) {
      toast.error('Failed to generate X-Report');
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">POS Shifts</h1>
        {activeShift ? (
          <Dialog>
            <DialogTrigger asChild>
              <Button variant="destructive"><PowerOff className="mr-2 h-4 w-4" /> Close Active Shift</Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader><DialogTitle>Close Shift</DialogTitle></DialogHeader>
              <Form {...closeForm}>
                <form onSubmit={closeForm.handleSubmit(onCloseSubmit)} className="space-y-4">
                  <FormField control={closeForm.control} name="actual_cash" render={({ field }) => (
                    <FormItem><FormLabel>Actual Cash Counted</FormLabel><FormControl><Input type="number" {...field} /></FormControl><FormMessage /></FormItem>
                  )} />
                  <FormField control={closeForm.control} name="notes" render={({ field }) => (
                    <FormItem><FormLabel>Notes</FormLabel><FormControl><Input {...field} /></FormControl><FormMessage /></FormItem>
                  )} />
                  <Button type="submit" className="w-full">Confirm Close</Button>
                </form>
              </Form>
            </DialogContent>
          </Dialog>
        ) : (
          <Dialog open={isOpening} onOpenChange={setIsOpening}>
            <DialogTrigger asChild>
              <Button className="bg-green-600 hover:bg-green-700"><Power className="mr-2 h-4 w-4" /> Open New Shift</Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader><DialogTitle>Open Shift</DialogTitle></DialogHeader>
              <Form {...openForm}>
                <form onSubmit={openForm.handleSubmit(onOpenSubmit)} className="space-y-4">
                  <FormField control={openForm.control} name="pos_terminal_id" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Terminal</FormLabel>
                      <Select onValueChange={field.onChange}>
                        <FormControl><SelectTrigger><SelectValue placeholder="Select terminal" /></SelectTrigger></FormControl>
                        <SelectContent>{terminals.map((t) => <SelectItem key={t.id} value={t.id}>{t.name}</SelectItem>)}</SelectContent>
                      </Select>
                    </FormItem>
                  )} />
                  <FormField control={openForm.control} name="opening_cash" render={({ field }) => (
                    <FormItem><FormLabel>Opening Cash Amount</FormLabel><FormControl><Input type="number" {...field} /></FormControl><FormMessage /></FormItem>
                  )} />
                  <Button type="submit" className="w-full">Open Shift</Button>
                </form>
              </Form>
            </DialogContent>
          </Dialog>
        )}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="md:col-span-2">
          <CardHeader><CardTitle>Shift History</CardTitle></CardHeader>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Opened At</TableHead>
                  <TableHead>Terminal</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead>Opening Cash</TableHead>
                  <TableHead className="text-right">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {shifts.map((shift) => (
                  <TableRow key={shift.id}>
                    <TableCell>{format(new Date(shift.opened_at), 'yyyy-MM-dd HH:mm')}</TableCell>
                    <TableCell>{terminals.find(t => t.id === shift.pos_terminal_id)?.name || 'Unknown'}</TableCell>
                    <TableCell><span className={`rounded-full px-2 py-1 text-xs font-semibold ${shift.status === 'open' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'}`}>{shift.status}</span></TableCell>
                    <TableCell>${shift.opening_cash.toFixed(2)}</TableCell>
                    <TableCell className="text-right">
                      <Button variant="ghost" size="icon" onClick={() => generateXReport(shift.id)}><FileText className="h-4 w-4" /></Button>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>

        <Card>
          <CardHeader><CardTitle className="flex items-center"><LayoutDashboard className="mr-2 h-5 w-5" /> Shift Report Preview</CardTitle></CardHeader>
          <CardContent>
            {xReport ? (
              <div className="space-y-4 text-sm">
                <div className="flex justify-between"><span>Opened:</span> <span className="font-medium">{format(new Date(xReport.opened_at), 'HH:mm')}</span></div>
                <div className="flex justify-between"><span>Opening Cash:</span> <span className="font-medium">${xReport.opening_cash.toFixed(2)}</span></div>
                <div className="flex justify-between border-t pt-2"><span>Total Sales:</span> <span className="font-medium text-green-600">+${xReport.total_sales.toFixed(2)}</span></div>
                <div className="flex justify-between"><span>Refunds:</span> <span className="font-medium text-red-600">-${xReport.total_refunds.toFixed(2)}</span></div>
                <div className="flex justify-between border-t pt-2 font-bold text-lg"><span>Expected Cash:</span> <span>${xReport.expected_cash.toFixed(2)}</span></div>
                <div className="text-xs text-gray-500 text-center pt-4 italic">X-Report generated at {format(new Date(), 'HH:mm')}</div>
              </div>
            ) : (
              <div className="text-center py-12 text-gray-500 italic">Select a shift to view report details</div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
