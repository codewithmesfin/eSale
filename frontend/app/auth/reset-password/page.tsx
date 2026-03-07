'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { toast } from 'sonner';
import apiClient from '@/services/api/client';

const resetRequestSchema = z.object({
  email: z.string().email(),
});

const resetSubmitSchema = z.object({
  token: z.string(),
  new_password: z.string().min(8),
});

export default function ResetPasswordPage() {
  const [isLoading, setIsLoading] = useState(false);
  const [tokenSent, setTokenSent] = useState(false);
  const router = useRouter();

  const requestForm = useForm<z.infer<typeof resetRequestSchema>>({
    resolver: zodResolver(resetRequestSchema),
    defaultValues: { email: '' },
  });

  const submitForm = useForm<z.infer<typeof resetSubmitSchema>>({
    resolver: zodResolver(resetSubmitSchema),
    defaultValues: { token: '', new_password: '' },
  });

  async function onRequestSubmit(values: z.infer<typeof resetRequestSchema>) {
    setIsLoading(true);
    try {
      await apiClient.post('/auth/request-password-reset', values);
      toast.success('Reset token sent to your email.');
      setTokenSent(true);
    } catch (error) {
      toast.error('Could not process request');
    } finally {
      setIsLoading(false);
    }
  }

  async function onResetSubmit(values: z.infer<typeof resetSubmitSchema>) {
    setIsLoading(true);
    try {
      await apiClient.post('/auth/reset-password', values);
      toast.success('Password updated successfully. Please login.');
      router.push('/auth/login');
    } catch (error) {
      toast.error('Password reset failed');
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="flex h-screen items-center justify-center bg-gray-100">
      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle className="text-2xl font-bold">Reset Password</CardTitle>
        </CardHeader>
        <CardContent>
          {!tokenSent ? (
            <Form {...requestForm}>
              <form onSubmit={requestForm.handleSubmit(onRequestSubmit)} className="space-y-4">
                <FormField
                  control={requestForm.control}
                  name="email"
                  render={({ field }) => (
                    <FormItem>
                      <FormLabel>Enter your email</FormLabel>
                      <FormControl>
                        <Input placeholder="email@example.com" {...field} />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />
                <Button type="submit" className="w-full" disabled={isLoading}>
                  {isLoading ? 'Sending...' : 'Send Reset Link'}
                </Button>
              </form>
            </Form>
          ) : (
            <Form {...submitForm}>
              <form onSubmit={submitForm.handleSubmit(onResetSubmit)} className="space-y-4">
                <FormField
                  control={submitForm.control}
                  name="token"
                  render={({ field }) => (
                    <FormItem>
                      <FormLabel>Reset Token</FormLabel>
                      <FormControl>
                        <Input placeholder="Token from email" {...field} />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />
                <FormField
                  control={submitForm.control}
                  name="new_password"
                  render={({ field }) => (
                    <FormItem>
                      <FormLabel>New Password</FormLabel>
                      <FormControl>
                        <Input type="password" placeholder="********" {...field} />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />
                <Button type="submit" className="w-full" disabled={isLoading}>
                  {isLoading ? 'Updating...' : 'Update Password'}
                </Button>
              </form>
            </Form>
          )}
        </CardContent>
        <CardFooter>
          <Button variant="link" className="w-full" onClick={() => router.push('/auth/login')}>
            Back to login
          </Button>
        </CardFooter>
      </Card>
    </div>
  );
}
