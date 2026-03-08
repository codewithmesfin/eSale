"use client";

import { useState, useEffect } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { posTerminalsAPI, posShiftsAPI, partiesAPI, itemsAPI, ordersAPI } from '@/services/api';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Input } from '@/components/ui/input';
import { Skeleton } from '@/components/ui/skeleton';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { ScrollArea } from '@/components/ui/scroll-area';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { toast } from 'sonner';
import { 
  Store, ShoppingCart, Plus, Minus, Trash2, Loader2, 
  CreditCard, DollarSign, User, Package, Clock, CheckCircle,
  XCircle, Lock, Unlock
} from 'lucide-react';
import { POSTerminal, POSShift, Party, Item, OrderCreate } from '@/types';

const posItemSchema = z.object({
  item_id: z.string(),
  quantity: z.number().min(1),
  unit_price: z.number(),
});

const posSchema = z.object({
  terminal_id: z.string().min(1, 'Terminal is required'),
  opening_amount: z.coerce.number().min(0, 'Opening amount must be positive'),
});

interface CartItem {
  item: Item;
  quantity: number;
  unit_price: number;
}

export default function POSPage() {
  const [selectedTerminal, setSelectedTerminal] = useState<POSTerminal | null>(null);
  const [currentShift, setCurrentShift] = useState<POSShift | null>(null);
  const [cart, setCart] = useState<CartItem[]>([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCustomer, setSelectedCustomer] = useState<Party | null>(null);
  const [isOpenShiftDialog, setIsOpenShiftDialog] = useState(false);
  const queryClient = useQueryClient();

  const { data: terminals, isLoading: loadingTerminals } = useQuery({
    queryKey: ['pos-terminals'],
    queryFn: async () => {
      const response = await posTerminalsAPI.list({ page_size: 100 });
      return response.items;
    },
  });

  const { data: customers } = useQuery({
    queryKey: ['parties', 'customer'],
    queryFn: async () => {
      const response = await partiesAPI.list({ party_type: 'customer', page_size: 100 });
      return response.items;
    },
  });

  const { data: items, isLoading: loadingItems } = useQuery({
    queryKey: ['items', searchTerm],
    queryFn: async () => {
      const response = await itemsAPI.list({ search: searchTerm, page_size: 50 });
      return response.items;
    },
  });

  const { data: shifts } = useQuery({
    queryKey: ['pos-shifts', selectedTerminal?.id],
    queryFn: async () => {
      if (!selectedTerminal) return { items: [] };
      const response = await posShiftsAPI.list({ page_size: 10 });
      const terminalShifts = response.items.filter((s: POSShift) => s.terminal_id === selectedTerminal.id);
      return { items: terminalShifts };
    },
    enabled: !!selectedTerminal,
  });

  const openShiftForm = useForm<z.infer<typeof posSchema>>({
    resolver: zodResolver(posSchema),
    defaultValues: {
      terminal_id: '',
      opening_amount: 0,
    },
  });

  const openShiftMutation = useMutation({
    mutationFn: posShiftsAPI.open,
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ['pos-shifts'] });
      setCurrentShift(data);
      toast.success('Shift opened successfully');
      setIsOpenShiftDialog(false);
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Failed to open shift');
    },
  });

  const closeShiftMutation = useMutation({
    mutationFn: ({ id, closingAmount }: { id: string; closingAmount: number }) => 
      posShiftsAPI.close(id, { closing_amount: closingAmount }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['pos-shifts'] });
      setCurrentShift(null);
      toast.success('Shift closed successfully');
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Failed to close shift');
    },
  });

  const createOrderMutation = useMutation({
    mutationFn: ordersAPI.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['orders'] });
      setCart([]);
      setSelectedCustomer(null);
      toast.success('Order placed successfully');
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Failed to place order');
    },
  });

  useEffect(() => {
    if (terminals && terminals.length > 0 && !selectedTerminal) {
      setSelectedTerminal(terminals[0]);
      openShiftForm.setValue('terminal_id', terminals[0].id);
    }
  }, [terminals]);

  useEffect(() => {
    if (shifts?.items && shifts.items.length > 0) {
      const openShift = shifts.items.find((s: POSShift) => s.status === 'open');
      if (openShift) {
        setCurrentShift(openShift);
      }
    }
  }, [shifts]);

  const addToCart = (item: Item) => {
    const existingItem = cart.find((c) => c.item.id === item.id);
    if (existingItem) {
      setCart(cart.map((c) => 
        c.item.id === item.id 
          ? { ...c, quantity: c.quantity + 1 }
          : c
      ));
    } else {
      setCart([...cart, { item, quantity: 1, unit_price: Number(item.default_price || 0) }]);
    }
  };

  const updateQuantity = (itemId: string, delta: number) => {
    setCart(cart.map((c) => {
      if (c.item.id === itemId) {
        const newQty = c.quantity + delta;
        return newQty > 0 ? { ...c, quantity: newQty } : c;
      }
      return c;
    }).filter((c) => c.quantity > 0));
  };

  const removeFromCart = (itemId: string) => {
    setCart(cart.filter((c) => c.item.id !== itemId));
  };

  const calculateTotal = () => {
    return cart.reduce((sum, item) => sum + (item.quantity * item.unit_price), 0);
  };

  const handleOpenShift = (values: z.infer<typeof posSchema>) => {
    openShiftMutation.mutate(values);
  };

  const handleCloseShift = () => {
    if (currentShift) {
      const closingAmount = calculateTotal();
      closeShiftMutation.mutate({ id: currentShift.id, closingAmount });
    }
  };

  const handlePlaceOrder = () => {
    if (!selectedCustomer) {
      toast.error('Please select a customer');
      return;
    }
    if (cart.length === 0) {
      toast.error('Cart is empty');
      return;
    }

    const orderData: OrderCreate = {
      order_type: 'sale',
      party_id: selectedCustomer.id,
      items: cart.map((item) => ({
        item_id: item.item.id,
        quantity: item.quantity,
        unit_price: item.unit_price,
      })),
    };

    createOrderMutation.mutate(orderData);
  };

  const filteredItems = items?.filter((item) => 
    item.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    item.item_code.toLowerCase().includes(searchTerm.toLowerCase())
  ) || [];

  return (
    <div className="h-[calc(100vh-4rem)] flex gap-6">
      {/* Products Section */}
      <div className="flex-1 flex flex-col">
        <Card className="flex-1 flex flex-col">
          <CardHeader className="pb-4">
            <div className="flex items-center justify-between">
              <CardTitle className="flex items-center gap-2">
                <Store className="h-5 w-5" />
                Products
              </CardTitle>
              <div className="flex items-center gap-2">
                {currentShift ? (
                  <Badge className="bg-green-100 text-green-800 gap-1">
                    <Clock className="h-3 w-3" />
                    Shift Open
                  </Badge>
                ) : (
                  <Badge variant="secondary" className="gap-1">
                    <Lock className="h-3 w-3" />
                    Shift Closed
                  </Badge>
                )}
              </div>
            </div>
            <Input
              placeholder="Search products..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="mt-2"
            />
          </CardHeader>
          <CardContent className="flex-1 overflow-y-auto">
            {loadingItems ? (
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                {Array.from({ length: 8 }).map((_, i) => (
                  <Skeleton key={i} className="h-32" />
                ))}
              </div>
            ) : (
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                {filteredItems.map((item) => (
                  <Button
                    key={item.id}
                    variant="outline"
                    className="h-28 flex flex-col items-start justify-between p-3 hover:bg-accent"
                    onClick={() => addToCart(item)}
                    disabled={!currentShift}
                  >
                    <div className="text-sm font-medium truncate w-full text-left">{item.name}</div>
                    <div className="text-xs text-muted-foreground">{item.item_code}</div>
                    <div className="font-bold text-green-600">
                      {item.default_price ? `$${Number(item.default_price).toFixed(2)}` : '-'}
                    </div>
                  </Button>
                ))}
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Cart Section */}
      <div className="w-[400px] flex flex-col">
        <Card className="flex-1 flex flex-col">
          <CardHeader className="pb-4">
            <CardTitle className="flex items-center gap-2">
              <ShoppingCart className="h-5 w-5" />
              Current Order
            </CardTitle>
            <div className="mt-2">
              <Select 
                value={selectedCustomer?.id || ''} 
                onValueChange={(value) => {
                  const customer = customers?.find((c) => c.id === value);
                  setSelectedCustomer(customer || null);
                }}
              >
                <SelectTrigger>
                  <SelectValue placeholder="Select Customer" />
                </SelectTrigger>
                <SelectContent>
                  {customers?.map((customer) => (
                    <SelectItem key={customer.id} value={customer.id}>{customer.name}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>
          </CardHeader>
          <CardContent className="flex-1 overflow-y-auto">
            {cart.length === 0 ? (
              <div className="text-center py-8 text-muted-foreground">
                <ShoppingCart className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>No items in cart</p>
              </div>
            ) : (
              <div className="space-y-3">
                {cart.map((cartItem) => (
                  <div key={cartItem.item.id} className="flex items-center justify-between p-2 border rounded-lg">
                    <div className="flex-1">
                      <div className="font-medium text-sm">{cartItem.item.name}</div>
                      <div className="text-xs text-muted-foreground">
                        ${cartItem.unit_price.toFixed(2)} x {cartItem.quantity}
                      </div>
                    </div>
                    <div className="flex items-center gap-2">
                      <Button
                        variant="outline"
                        size="icon"
                        className="h-7 w-7"
                        onClick={() => updateQuantity(cartItem.item.id, -1)}
                      >
                        <Minus className="h-3 w-3" />
                      </Button>
                      <span className="w-8 text-center">{cartItem.quantity}</span>
                      <Button
                        variant="outline"
                        size="icon"
                        className="h-7 w-7"
                        onClick={() => updateQuantity(cartItem.item.id, 1)}
                      >
                        <Plus className="h-3 w-3" />
                      </Button>
                      <Button
                        variant="ghost"
                        size="icon"
                        className="h-7 w-7 text-red-500"
                        onClick={() => removeFromCart(cartItem.item.id)}
                      >
                        <Trash2 className="h-4 w-4" />
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </CardContent>
          <div className="border-t p-4 space-y-4">
            <div className="flex justify-between text-lg font-bold">
              <span>Total</span>
              <span>${calculateTotal().toFixed(2)}</span>
            </div>
            <div className="flex gap-2">
              {currentShift ? (
                <>
                  <Button 
                    className="flex-1" 
                    onClick={handlePlaceOrder}
                    disabled={cart.length === 0 || !selectedCustomer || createOrderMutation.isPending}
                  >
                    {createOrderMutation.isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
                    Place Order
                  </Button>
                  <Button variant="outline" onClick={handleCloseShift}>
                    Close Shift
                  </Button>
                </>
              ) : (
                <Dialog open={isOpenShiftDialog} onOpenChange={setIsOpenShiftDialog}>
                  <DialogTrigger>
                    <Button className="w-full">
                      <Unlock className="mr-2 h-4 w-4" />
                      Open Shift
                    </Button>
                  </DialogTrigger>
                  <DialogContent>
                    <DialogHeader>
                      <DialogTitle>Open POS Shift</DialogTitle>
                      <DialogDescription>Enter the opening amount for the shift.</DialogDescription>
                    </DialogHeader>
                    <Form {...openShiftForm}>
                      <form onSubmit={openShiftForm.handleSubmit(handleOpenShift)} className="space-y-4">
                        <FormField control={openShiftForm.control} name="terminal_id" render={({ field }) => (
                          <FormItem>
                            <FormLabel>Terminal</FormLabel>
                            <Select onValueChange={field.onChange} defaultValue={field.value}>
                              <FormControl><SelectTrigger><SelectValue placeholder="Select terminal" /></SelectTrigger></FormControl>
                              <SelectContent>
                                {terminals?.map((terminal) => (
                                  <SelectItem key={terminal.id} value={terminal.id}>{terminal.name}</SelectItem>
                                ))}
                              </SelectContent>
                            </Select>
                          </FormItem>
                        )} />
                        <FormField control={openShiftForm.control} name="opening_amount" render={({ field }) => (
                          <FormItem>
                            <FormLabel>Opening Amount</FormLabel>
                            <FormControl><Input type="number" step="0.01" placeholder="0.00" {...field} /></FormControl>
                          </FormItem>
                        )} />
                        <DialogFooter>
                          <Button type="submit" disabled={openShiftMutation.isPending}>
                            {openShiftMutation.isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
                            Open Shift
                          </Button>
                        </DialogFooter>
                      </form>
                    </Form>
                  </DialogContent>
                </Dialog>
              )}
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}
