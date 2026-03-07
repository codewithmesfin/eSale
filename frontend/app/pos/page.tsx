'use client';

import { useState, useEffect } from 'react';
import { Item, POSShift, POSTerminal } from '@/types';
import apiClient from '@/services/api/client';
import { Button } from '@/components/ui/button';
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { toast } from 'sonner';
import { ShoppingCart, Plus, Minus, Trash, Search, CreditCard, Banknote } from 'lucide-react';

interface CartItem extends Item {
  quantity: number;
}

export default function POSPage() {
  const [items, setItems] = useState<Item[]>([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [cart, setCart] = useState<CartItem[]>([]);
  const [activeShift, setActiveShift] = useState<POSShift | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const fetchItems = async () => {
    try {
      const res = await apiClient.get('/items/');
      setItems(res.data);
    } catch (error) {
      toast.error('Failed to fetch items');
    }
  };

  const checkActiveShift = async () => {
    try {
      const res = await apiClient.get('/pos-shifts/?status=open');
      if (res.data.length > 0) {
        setActiveShift(res.data[0]);
      }
    } catch (error) {
      console.error('Error checking active shift');
    }
  };

  useEffect(() => {
    fetchItems();
    checkActiveShift();
  }, []);

  const addToCart = (item: Item) => {
    setCart((prev) => {
      const existing = prev.find((i) => i.id === item.id);
      if (existing) {
        return prev.map((i) => (i.id === item.id ? { ...i, quantity: i.quantity + 1 } : i));
      }
      return [...prev, { ...item, quantity: 1 }];
    });
  };

  const removeFromCart = (id: string) => {
    setCart((prev) => prev.filter((i) => i.id !== id));
  };

  const updateQuantity = (id: string, delta: number) => {
    setCart((prev) =>
      prev.map((i) => {
        if (i.id === id) {
          const newQty = Math.max(1, i.quantity + delta);
          return { ...i, quantity: newQty };
        }
        return i;
      })
    );
  };

  const total = cart.reduce((sum, item) => sum + (item.default_price || 0) * item.quantity, 0);

  const handleCheckout = async (paymentMethod: string) => {
    if (!activeShift) {
      toast.error('No active shift found. Please open a shift first.');
      return;
    }
    if (cart.length === 0) return;

    setIsLoading(true);
    try {
      // 1. Create Invoice/Order (Simplified for POS)
      const orderRes = await apiClient.post('/orders/', {
        order_number: `POS-${Date.now()}`,
        status: 'completed',
        subtotal: total,
        grand_total: total,
        items: cart.map((item, idx) => ({
          item_id: item.id,
          line_number: idx + 1,
          product_description: item.name,
          quantity: item.quantity,
          unit_price: item.default_price,
          total_line_amount: (item.default_price || 0) * item.quantity,
        })),
      });

      // 2. Register Transaction in Shift
      await apiClient.post('/pos-shifts/transactions', {
        shift_id: activeShift.id,
        transaction_type: 'sale',
        amount: total,
        reference_number: orderRes.data.order_number,
      });

      toast.success('Sale completed successfully!');
      setCart([]);
    } catch (error) {
      toast.error('Checkout failed');
    } finally {
      setIsLoading(false);
    }
  };

  const filteredItems = items.filter((item) =>
    item.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    item.item_code.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="flex h-full gap-6">
      <div className="flex-1 flex flex-col space-y-4">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400" />
          <Input
            placeholder="Search items by name or code..."
            className="pl-10"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 overflow-y-auto">
          {filteredItems.map((item) => (
            <Card key={item.id} className="cursor-pointer hover:border-blue-500 transition-colors" onClick={() => addToCart(item)}>
              <CardHeader className="p-4 pb-2">
                <CardTitle className="text-sm">{item.name}</CardTitle>
              </CardHeader>
              <CardContent className="p-4 pt-0">
                <p className="text-xs text-gray-500">{item.item_code}</p>
                <p className="text-lg font-bold mt-2">${item.default_price?.toFixed(2)}</p>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>

      <Card className="w-96 flex flex-col">
        <CardHeader>
          <CardTitle className="flex items-center">
            <ShoppingCart className="mr-2 h-5 w-5" /> Current Sale
          </CardTitle>
        </CardHeader>
        <CardContent className="flex-1 overflow-y-auto p-0">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Item</TableHead>
                <TableHead className="text-center">Qty</TableHead>
                <TableHead className="text-right">Price</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {cart.map((item) => (
                <TableRow key={item.id}>
                  <TableCell>
                    <div className="font-medium text-sm">{item.name}</div>
                    <button className="text-xs text-red-600 hover:underline" onClick={() => removeFromCart(item.id)}>Remove</button>
                  </TableCell>
                  <TableCell>
                    <div className="flex items-center justify-center space-x-2">
                      <Button variant="outline" size="icon" className="h-6 w-6" onClick={() => updateQuantity(item.id, -1)}><Minus className="h-3 w-3" /></Button>
                      <span className="text-sm">{item.quantity}</span>
                      <Button variant="outline" size="icon" className="h-6 w-6" onClick={() => updateQuantity(item.id, 1)}><Plus className="h-3 w-3" /></Button>
                    </div>
                  </TableCell>
                  <TableCell className="text-right text-sm">
                    ${((item.default_price || 0) * item.quantity).toFixed(2)}
                  </TableCell>
                </TableRow>
              ))}
              {cart.length === 0 && (
                <TableRow><TableCell colSpan={3} className="text-center text-gray-500 py-8">Cart is empty</TableCell></TableRow>
              )}
            </TableBody>
          </Table>
        </CardContent>
        <CardFooter className="flex-col border-t p-6 space-y-4">
          <div className="flex justify-between w-full text-xl font-bold">
            <span>Total</span>
            <span>${total.toFixed(2)}</span>
          </div>
          <div className="grid grid-cols-2 gap-4 w-full">
            <Button className="h-12 bg-green-600 hover:bg-green-700" disabled={isLoading || cart.length === 0} onClick={() => handleCheckout('cash')}>
              <Banknote className="mr-2 h-4 w-4" /> Cash
            </Button>
            <Button className="h-12 bg-blue-600 hover:bg-blue-700" disabled={isLoading || cart.length === 0} onClick={() => handleCheckout('card')}>
              <CreditCard className="mr-2 h-4 w-4" /> Card
            </Button>
          </div>
        </CardFooter>
      </Card>
    </div>
  );
}
