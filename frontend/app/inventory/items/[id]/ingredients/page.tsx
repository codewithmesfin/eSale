'use client';

import { useState, useEffect } from 'react';
import { useParams } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import { Item } from '@/types';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';
import { Plus, Trash, ArrowLeft } from 'lucide-react';
import Link from 'next/link';

const ingredientSchema = z.object({
  component_item_id: z.string().min(1),
  quantity: z.number().gt(0),
  unit: z.string(),
  configuration_name: z.string().min(1),
});

export default function IngredientsPage() {
  const { id } = useParams();
  const [parentItem, setParentItem] = useState<Item | null>(null);
  const [ingredients, setIngredients] = useState<any[]>([]);
  const [allItems, setAllItems] = useState<Item[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const form = useForm<z.infer<typeof ingredientSchema>>({
    resolver: zodResolver(ingredientSchema),
    defaultValues: { component_item_id: '', quantity: 1, unit: '', configuration_name: 'Bill of Materials' },
  });

  const fetchData = async () => {
    try {
      const [pRes, iRes, aRes] = await Promise.all([
        apiClient.get(`/items/${id}`),
        apiClient.get(`/items/${id}/ingredients`),
        apiClient.get('/items/'),
      ]);
      setParentItem(pRes.data);
      setIngredients(iRes.data);
      setAllItems(aRes.data.filter((i: Item) => i.id !== id));
    } catch (error) {
      toast.error('Failed to load data');
    }
  };

  useEffect(() => {
    fetchData();
  }, [id]);

  const onSubmit = async (values: z.infer<typeof ingredientSchema>) => {
    setIsLoading(true);
    try {
      await apiClient.post(`/items/${id}/ingredients`, values);
      toast.success('Added successfully');
      fetchData();
      form.reset({ ...form.getValues(), component_item_id: '' });
    } catch (error) {
      toast.error('Failed to add component');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center space-x-4">
        <Link href="/inventory/items">
          <Button variant="outline" size="icon"><ArrowLeft className="h-4 w-4" /></Button>
        </Link>
        <h1 className="text-3xl font-bold">Configure: {parentItem?.name}</h1>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="md:col-span-1">
          <CardHeader><CardTitle>Add Component / Ingredient</CardTitle></CardHeader>
          <CardContent>
            <Form {...form}>
              <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
                <FormField control={form.control} name="configuration_name" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Configuration Mode (e.g. BOM, Recipe)</FormLabel>
                    <FormControl><Input {...field} /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <FormField control={form.control} name="component_item_id" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Component Item</FormLabel>
                    <Select onValueChange={field.onChange} value={field.value}>
                      <FormControl><SelectTrigger><SelectValue placeholder="Select item" /></SelectTrigger></FormControl>
                      <SelectContent>
                        {allItems.map((item) => (
                          <SelectItem key={item.id} value={item.id}>{item.name} ({item.item_code})</SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                    <FormMessage />
                  </FormItem>
                )} />
                <div className="grid grid-cols-2 gap-4">
                  <FormField control={form.control} name="quantity" render={({ field }) => (
                    <FormItem><FormLabel>Qty</FormLabel><FormControl><Input type="number" {...field} /></FormControl><FormMessage /></FormItem>
                  )} />
                  <FormField control={form.control} name="unit" render={({ field }) => (
                    <FormItem><FormLabel>Unit</FormLabel><FormControl><Input placeholder="e.g. kg, ml" {...field} /></FormControl><FormMessage /></FormItem>
                  )} />
                </div>
                <Button type="submit" className="w-full" disabled={isLoading}>Add to Configuration</Button>
              </form>
            </Form>
          </CardContent>
        </Card>

        <Card className="md:col-span-2">
          <CardHeader><CardTitle>Current Configuration</CardTitle></CardHeader>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Component</TableHead>
                  <TableHead>Quantity</TableHead>
                  <TableHead>Mode</TableHead>
                  <TableHead className="text-right">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {ingredients.map((ing) => (
                  <TableRow key={ing.id}>
                    <TableCell className="font-medium">
                      {allItems.find(i => i.id === ing.component_item_id)?.name || ing.component_item_id.slice(0,8)}
                    </TableCell>
                    <TableCell>{ing.quantity} {ing.unit}</TableCell>
                    <TableCell><span className="text-xs bg-slate-100 px-2 py-1 rounded">{ing.configuration_name}</span></TableCell>
                    <TableCell className="text-right">
                      <Button variant="ghost" size="icon" className="text-red-600"><Trash className="h-4 w-4" /></Button>
                    </TableCell>
                  </TableRow>
                ))}
                {ingredients.length === 0 && (
                  <TableRow><TableCell colSpan={4} className="text-center py-12 text-gray-500 italic">No components configured yet</TableCell></TableRow>
                )}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
