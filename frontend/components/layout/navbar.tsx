'use client';

import { useAppSelector, useAppDispatch } from '@/lib/hooks';
import { logout } from '@/lib/features/auth/authSlice';
import { Button } from '@/components/ui/button';
import { useRouter } from 'next/navigation';
import { LogOut, User } from 'lucide-react';

export default function Navbar() {
  const user = useAppSelector((state) => state.auth.user);
  const dispatch = useAppDispatch();
  const router = useRouter();

  const handleLogout = () => {
    dispatch(logout());
    router.push('/auth/login');
  };

  return (
    <header className="flex h-16 items-center justify-between border-b bg-white px-8 shadow-sm">
      <div className="flex items-center space-x-4">
        <span className="font-semibold text-gray-700">Dashboard</span>
      </div>
      <div className="flex items-center space-x-6">
        <div className="flex items-center space-x-2 text-sm font-medium text-gray-600">
          <User className="h-4 w-4" />
          <span>{user?.first_name || 'User'}</span>
        </div>
        <Button variant="ghost" size="sm" onClick={handleLogout} className="text-gray-600 hover:text-red-600">
          <LogOut className="mr-2 h-4 w-4" />
          Logout
        </Button>
      </div>
    </header>
  );
}
