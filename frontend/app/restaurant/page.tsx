'use client';

import { useState, useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';
import { User, Users, ClipboardList } from 'lucide-react';

const waiterShiftSchema = z.object({
  user_id: z.string().min(1),
  table_number: z.string().min(1),
});

export default function RestaurantPage() {
  const [shifts, setShifts] = useState<any[]>([]);
  const [waiters, setWaiters] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const form = useForm<z.infer<typeof waiterShiftSchema>>({
    resolver: zodResolver(waiterShiftSchema),
    defaultValues: { user_id: '', table_number: '' },
  });

  const fetchData = async () => {
    try {
      const [sRes, uRes] = await Promise.all([
        apiClient.get('/restaurant/'),
        apiClient.get('/users/'),
      ]);
      setShifts(sRes.data);
      setWaiters(uRes.data);
    } catch (error) {
      toast.error('Failed to load restaurant data');
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const onSubmit = async (values: z.infer<typeof waiterShiftSchema>) => {
    setIsLoading(true);
    try {
      await apiClient.post('/restaurant/', values);
      toast.success('Assignment created');
      fetchData();
      form.reset();
    } catch (error) {
      toast.error('Failed to assign waiter');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Restaurant Operations</h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="md:col-span-1">
          <CardHeader><CardTitle className="flex items-center"><User className="mr-2 h-5 w-5" /> Waiter Assignment</CardTitle></CardHeader>
          <CardContent>
            <Form {...form}>
              <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
                <FormField control={form.control} name="user_id" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Waiter / Staff</FormLabel>
                    <Select onValueChange={field.onChange} value={field.value}>
                      <FormControl><SelectTrigger><SelectValue placeholder="Select staff" /></SelectTrigger></FormControl>
                      <SelectContent>
                        {waiters.map((w) => (
                          <SelectItem key={w.id} value={w.id}>{w.first_name} {w.last_name}</SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </FormItem>
                )} />
                <FormField control={form.control} name="table_number" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Table Number</FormLabel>
                    <FormControl><Input placeholder="e.g. Table 5" {...field} /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <Button type="submit" className="w-full" disabled={isLoading}>Assign Waiter</Button>
              </form>
            </Form>
          </CardContent>
        </Card>

        <Card className="md:col-span-2">
          <CardHeader><CardTitle className="flex items-center"><ClipboardList className="mr-2 h-5 w-5" /> Active Tables</CardTitle></CardHeader>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Table</TableHead>
                  <TableHead>Waiter</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead>Order Ref</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {shifts.map((s) => (
                  <TableRow key={s.id}>
                    <TableCell className="font-bold">{s.table_number}</TableCell>
                    <TableCell>{waiters.find(w => w.id === s.user_id)?.first_name || 'Staff'}</TableCell>
                    <TableCell><span className="text-xs bg-green-100 text-green-800 px-2 py-1 rounded-full uppercase font-semibold">{s.status}</span></TableCell>
                    <TableCell>{s.order_id ? s.order_id.slice(0,8) : 'No active order'}</TableCell>
                  </TableRow>
                ))}
                {shifts.length === 0 && (
                  <TableRow><TableCell colSpan={4} className="text-center py-12 text-gray-500 italic">No active tables</TableCell></TableRow>
                )}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
