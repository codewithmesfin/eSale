"use client";
import { useState } from 'react';
import { useAppSelector } from '@/hooks/redux';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { ShoppingCart, Box, Users, TrendingUp, TrendingDown, DollarSign } from 'lucide-react';
import { useQuery } from '@tanstack/react-query';
import api from '@/services/api/axios';
import { Skeleton } from '@/components/ui/skeleton';
import { cn } from '@/lib/utils';

export default function DashboardPage() {
  const user = useAppSelector((state) => state.auth.user);
  const { data: stats, isLoading } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: async () => {
      const response = await api.get('/reports/summary');
      return response.data;
    },
    enabled: !!user,
  });

  const cards = [
    { title: 'Total Sales', value: '$12,345', icon: DollarSign, color: 'text-green-600', trend: '+12.5%', isUp: true },
    { title: 'Active Orders', value: '45', icon: ShoppingCart, color: 'text-blue-600', trend: '+3.2%', isUp: true },
    { title: 'Low Stock Items', value: '12', icon: Box, color: 'text-red-600', trend: '-2.1%', isUp: false },
    { title: 'Total Customers', value: '1,234', icon: Users, color: 'text-purple-600', trend: '+5.4%', isUp: true },
  ];

  return (
    <div className="space-y-8">
      <h2 className="text-3xl font-bold tracking-tight">Dashboard Overview</h2>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {cards.map((card) => (
          <Card key={card.title}>
            <CardHeader className="flex flex-row items-center justify-between pb-2 space-y-0">
              <CardTitle className="text-sm font-medium">{card.title}</CardTitle>
              <card.icon className={cn("w-4 h-4", card.color)} />
            </CardHeader>
            <CardContent>
              {isLoading ? <Skeleton className="h-8 w-24" /> : (
                <>
                  <div className="text-2xl font-bold">{card.value}</div>
                  <p className="text-xs text-muted-foreground mt-1">
                    <span className={cn("inline-flex items-center", card.isUp ? "text-green-600" : "text-red-600")}>
                      {card.isUp ? <TrendingUp className="w-3 h-3 mr-1" /> : <TrendingDown className="w-3 h-3 mr-1" />}
                      {card.trend}
                    </span> from last month
                  </p>
                </>
              )}
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
