'use client';

import { useState, useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import { Role, Permission } from '@/types';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { toast } from 'sonner';
import { Plus, Trash } from 'lucide-react';

const roleSchema = z.object({
  name: z.string().min(3),
  description: z.string().optional(),
});

const permissionSchema = z.object({
  resource: z.string().min(2),
  action: z.string().min(2),
});

export default function RBACPage() {
  const [roles, setRoles] = useState<Role[]>([]);
  const [permissions, setPermissions] = useState<Permission[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const fetchRBAC = async () => {
    try {
      const [roleRes, permRes] = await Promise.all([
        apiClient.get('/roles/'),
        apiClient.get('/permissions/'),
      ]);
      setRoles(roleRes.data);
      setPermissions(permRes.data);
    } catch (error) {
      toast.error('Failed to fetch roles/permissions');
    }
  };

  useEffect(() => {
    fetchRBAC();
  }, []);

  const roleForm = useForm<z.infer<typeof roleSchema>>({
    resolver: zodResolver(roleSchema),
    defaultValues: { name: '', description: '' },
  });

  const permForm = useForm<z.infer<typeof permissionSchema>>({
    resolver: zodResolver(permissionSchema),
    defaultValues: { resource: '', action: '' },
  });

  const onRoleSubmit = async (values: z.infer<typeof roleSchema>) => {
    setIsLoading(true);
    try {
      await apiClient.post('/roles/', values);
      toast.success('Role created successfully');
      roleForm.reset();
      fetchRBAC();
    } catch (error) {
      toast.error('Role creation failed');
    } finally {
      setIsLoading(false);
    }
  };

  const onPermSubmit = async (values: z.infer<typeof permissionSchema>) => {
    setIsLoading(true);
    try {
      await apiClient.post('/permissions/', values);
      toast.success('Permission created successfully');
      permForm.reset();
      fetchRBAC();
    } catch (error) {
      toast.error('Permission creation failed');
    } finally {
      setIsLoading(false);
    }
  };

  const deleteRole = async (id: string) => {
    try {
      await apiClient.delete(`/roles/${id}`);
      toast.success('Role deleted');
      fetchRBAC();
    } catch (error) {
      toast.error('Role delete failed');
    }
  };

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">RBAC Management</h1>
      <Tabs defaultValue="roles">
        <TabsList className="grid w-[400px] grid-cols-2">
          <TabsTrigger value="roles">Roles</TabsTrigger>
          <TabsTrigger value="permissions">Permissions</TabsTrigger>
        </TabsList>
        <TabsContent value="roles" className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <Card className="md:col-span-1">
              <CardHeader><CardTitle>Add New Role</CardTitle></CardHeader>
              <CardContent>
                <Form {...roleForm}>
                  <form onSubmit={roleForm.handleSubmit(onRoleSubmit)} className="space-y-4">
                    <FormField control={roleForm.control} name="name" render={({ field }) => (
                      <FormItem>
                        <FormLabel>Role Name</FormLabel>
                        <FormControl><Input {...field} /></FormControl>
                        <FormMessage />
                      </FormItem>
                    )} />
                    <FormField control={roleForm.control} name="description" render={({ field }) => (
                      <FormItem>
                        <FormLabel>Description</FormLabel>
                        <FormControl><Input {...field} /></FormControl>
                        <FormMessage />
                      </FormItem>
                    )} />
                    <Button type="submit" className="w-full" disabled={isLoading}>
                      Create Role
                    </Button>
                  </form>
                </Form>
              </CardContent>
            </Card>
            <Card className="md:col-span-2">
              <CardHeader><CardTitle>Existing Roles</CardTitle></CardHeader>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Name</TableHead>
                      <TableHead>Description</TableHead>
                      <TableHead className="text-right">Actions</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {roles.map((role) => (
                      <TableRow key={role.id}>
                        <TableCell className="font-medium">{role.name}</TableCell>
                        <TableCell>{role.description}</TableCell>
                        <TableCell className="text-right">
                          <Button variant="ghost" size="icon" onClick={() => deleteRole(role.id)}>
                            <Trash className="h-4 w-4 text-red-600" />
                          </Button>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
        <TabsContent value="permissions" className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <Card className="md:col-span-1">
              <CardHeader><CardTitle>Add New Permission</CardTitle></CardHeader>
              <CardContent>
                <Form {...permForm}>
                  <form onSubmit={permForm.handleSubmit(onPermSubmit)} className="space-y-4">
                    <FormField control={permForm.control} name="resource" render={({ field }) => (
                      <FormItem>
                        <FormLabel>Resource</FormLabel>
                        <FormControl><Input placeholder="e.g. users, items" {...field} /></FormControl>
                        <FormMessage />
                      </FormItem>
                    )} />
                    <FormField control={permForm.control} name="action" render={({ field }) => (
                      <FormItem>
                        <FormLabel>Action</FormLabel>
                        <FormControl><Input placeholder="e.g. read, create, delete" {...field} /></FormControl>
                        <FormMessage />
                      </FormItem>
                    )} />
                    <Button type="submit" className="w-full" disabled={isLoading}>
                      Create Permission
                    </Button>
                  </form>
                </Form>
              </CardContent>
            </Card>
            <Card className="md:col-span-2">
              <CardHeader><CardTitle>Permissions List</CardTitle></CardHeader>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Resource</TableHead>
                      <TableHead>Action</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {permissions.map((perm) => (
                      <TableRow key={perm.id}>
                        <TableCell>{perm.resource}</TableCell>
                        <TableCell>{perm.action}</TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
      </Tabs>
    </div>
  );
}
