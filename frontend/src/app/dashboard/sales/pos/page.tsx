"use client";
import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import api from '@/services/api/axios';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle, CardFooter } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { ShoppingCart, Search, User, Trash2, Plus, Minus, Store } from 'lucide-react';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Separator } from '@/components/ui/separator';

export default function POSPage() {
  const [cart, setCart] = useState<any[]>([]);
  const { data: items } = useQuery({ queryKey: ['pos-items'], queryFn: async () => (await api.get('/items')).data });
  const subtotal = cart.reduce((acc, item) => acc + (item.default_price || 0) * item.quantity, 0);

  return (
    <div className="flex h-[calc(100vh-140px)] gap-4">
      <div className="flex-1 flex flex-col gap-4">
        <div className="bg-white p-4 rounded-lg border shadow-sm flex gap-4"><Input placeholder="Search products..." /><Button variant="outline"><User className="h-4 w-4 mr-2" /> Guest</Button></div>
        <ScrollArea className="flex-1">
          <div className="grid grid-cols-3 gap-4">
            {items?.map((item: any) => (
              <Card key={item.id} className="cursor-pointer" onClick={() => setCart([...cart, {...item, quantity: 1}])}>
                <div className="h-24 bg-gray-100 flex items-center justify-center"><Store className="text-gray-300" /></div>
                <CardHeader className="p-3"><CardTitle className="text-sm">{item.name}</CardTitle></CardHeader>
              </Card>
            ))}
          </div>
        </ScrollArea>
      </div>
      <div className="w-80 flex flex-col bg-white border rounded-lg shadow-lg">
        <div className="p-4 border-b font-bold flex justify-between"><span>Cart</span><Button variant="ghost" size="icon" onClick={() => setCart([])}><Trash2 className="h-4 w-4 text-red-500" /></Button></div>
        <ScrollArea className="flex-1 p-4">
          {cart.map((item, idx) => <div key={idx} className="mb-2 text-sm flex justify-between"><span>{item.name} x {item.quantity}</span><span>${item.default_price || 0}</span></div>)}
        </ScrollArea>
        <div className="p-4 border-t bg-gray-50 flex justify-between font-bold"><span>Total</span><span>${subtotal.toFixed(2)}</span></div>
        <CardFooter className="p-4"><Button className="w-full h-12">Pay Now</Button></CardFooter>
      </div>
    </div>
  );
}
