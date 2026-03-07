'use client';

import { useState, useEffect } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import apiClient from '@/services/api/client';
import { toast } from 'sonner';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import { Percent, Key, Plus } from 'lucide-react';

const taxSchema = z.object({
  code: z.string().min(1),
  description: z.string().optional(),
  rate: z.number(),
  tax_type: z.string().min(1),
});

type TaxFormValues = {
  code: string;
  description?: string;
  rate: number;
  tax_type: string;
};

export default function TaxSettingsPage() {
  const [taxCodes, setTaxCodes] = useState<any[]>([]);
  const [credentials, setCredentials] = useState<any[]>([]);

  const taxForm = useForm<z.infer<typeof taxSchema>>({
    resolver: zodResolver(taxSchema),
    defaultValues: { code: '', description: '', rate: 0, tax_type: 'VAT' },
  });

  const fetchData = async () => {
    try {
      const [taxRes, credRes] = await Promise.all([
        apiClient.get('/tax-codes/'),
        apiClient.get('/api-credentials/'),
      ]);
      setTaxCodes(taxRes.data);
      setCredentials(credRes.data);
    } catch (error) {
      toast.error('Failed to fetch settings');
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const onTaxSubmit = async (values: z.infer<typeof taxSchema>) => {
    try {
      await apiClient.post('/tax-codes/', values);
      toast.success('Tax code created');
      taxForm.reset();
      fetchData();
    } catch (error) {
      toast.error('Failed to create tax code');
    }
  };

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Tax & Credentials Settings</h1>
      <Tabs defaultValue="tax">
        <TabsList className="grid w-full grid-cols-2">
          <TabsTrigger value="tax"><Percent className="mr-2 h-4 w-4" /> Tax Codes</TabsTrigger>
          <TabsTrigger value="api"><Key className="mr-2 h-4 w-4" /> API Credentials</TabsTrigger>
        </TabsList>
        <TabsContent value="tax" className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <Card className="md:col-span-1">
              <CardHeader><CardTitle>Add Tax Code</CardTitle></CardHeader>
              <CardContent>
                <Form {...taxForm}>
                  <form onSubmit={taxForm.handleSubmit(onTaxSubmit)} className="space-y-4">
                    <FormField control={taxForm.control} name="code" render={({ field }) => (
                      <FormItem><FormLabel>Tax Code</FormLabel><FormControl><Input {...field} /></FormControl><FormMessage /></FormItem>
                    )} />
                    <FormField control={taxForm.control} name="rate" render={({ field }) => (
                      <FormItem><FormLabel>Rate (%)</FormLabel><FormControl><Input type="number" {...field} /></FormControl><FormMessage /></FormItem>
                    )} />
                    <FormField control={taxForm.control} name="tax_type" render={({ field }) => (
                      <FormItem><FormLabel>Type</FormLabel><FormControl><Input {...field} /></FormControl><FormMessage /></FormItem>
                    )} />
                    <Button type="submit" className="w-full">Create Tax Code</Button>
                  </form>
                </Form>
              </CardContent>
            </Card>
            <Card className="md:col-span-2">
              <CardHeader><CardTitle>Existing Tax Codes</CardTitle></CardHeader>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Code</TableHead>
                      <TableHead>Type</TableHead>
                      <TableHead className="text-right">Rate (%)</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {taxCodes.map((tc) => (
                      <TableRow key={tc.id}>
                        <TableCell className="font-mono font-bold">{tc.code}</TableCell>
                        <TableCell>{tc.tax_type}</TableCell>
                        <TableCell className="text-right">{tc.rate}%</TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
        <TabsContent value="api">
          <Card>
            <CardHeader><CardTitle>eInvoice & External API Credentials</CardTitle></CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Provider</TableHead>
                    <TableHead>Key ID</TableHead>
                    <TableHead>Status</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {credentials.map((cred) => (
                    <TableRow key={cred.id}>
                      <TableCell className="font-bold">{cred.provider || 'Internal'}</TableCell>
                      <TableCell className="font-mono">{cred.api_key_id}</TableCell>
                      <TableCell><span className="text-green-600 font-medium">Active</span></TableCell>
                    </TableRow>
                  ))}
                  {credentials.length === 0 && (
                    <TableRow><TableCell colSpan={3} className="text-center py-8 italic text-gray-500">No credentials configured</TableCell></TableRow>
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
