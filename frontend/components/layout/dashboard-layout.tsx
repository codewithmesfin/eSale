'use client';

import { useEffect, useState } from 'react';
import { useRouter, usePathname } from 'next/navigation';
import Sidebar from '@/components/layout/sidebar';
import Navbar from '@/components/layout/navbar';
import { useAppSelector, useAppDispatch } from '@/lib/hooks';
import { setAuth } from '@/lib/features/auth/authSlice';
import apiClient from '@/services/api/client';
import { Toaster } from '@/components/ui/sonner';

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const isAuthenticated = useAppSelector((state) => state.auth.isAuthenticated);
  const dispatch = useAppDispatch();
  const router = useRouter();
  const pathname = usePathname();
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    const initAuth = async () => {
      const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
      if (token && !isAuthenticated) {
        try {
          const res = await apiClient.get('/auth/me');
          dispatch(setAuth(res.data));
        } catch (err) {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
        }
      }
      setMounted(true);
    };

    initAuth();
  }, [dispatch, isAuthenticated]);

  useEffect(() => {
    if (mounted && !isAuthenticated && !pathname.startsWith('/auth')) {
      router.push('/auth/login');
    }
  }, [mounted, isAuthenticated, pathname, router]);

  if (!mounted) return null;

  if (pathname.startsWith('/auth')) {
    return (
      <>
        {children}
        <Toaster />
      </>
    );
  }

  return (
    <div className="flex min-h-screen bg-gray-50">
      <Sidebar />
      <div className="flex flex-1 flex-col">
        <Navbar />
        <main className="flex-1 overflow-y-auto p-8">{children}</main>
        <Toaster />
      </div>
    </div>
  );
}
