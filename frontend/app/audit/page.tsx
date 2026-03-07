'use client';

import { useState, useEffect } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import apiClient from '@/services/api/client';
import { toast } from 'sonner';
import { History, ShieldAlert } from 'lucide-react';

export default function AuditPage() {
  const [logs, setLogs] = useState<any[]>([]);

  const fetchLogs = async () => {
    try {
      const res = await apiClient.get('/activity-logs/');
      setLogs(res.data);
    } catch (error) {
      toast.error('Failed to fetch activity logs');
    }
  };

  useEffect(() => {
    fetchLogs();
  }, []);

  return (
    <div className="space-y-6">
      <div className="flex items-center space-x-2">
        <ShieldAlert className="h-8 w-8 text-slate-800" />
        <h1 className="text-3xl font-bold">Audit Logs & Activity Monitoring</h1>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center text-lg"><History className="mr-2 h-5 w-5" /> Recent Activity</CardTitle>
        </CardHeader>
        <CardContent className="p-0">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Event</TableHead>
                <TableHead>Details</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {logs.map((log) => (
                <TableRow key={log.id}>
                  <TableCell className="font-semibold text-slate-800 uppercase text-xs">{log.event}</TableCell>
                  <TableCell className="text-sm font-mono text-gray-600">{JSON.stringify(log.details)}</TableCell>
                </TableRow>
              ))}
              {logs.length === 0 && (
                <TableRow><TableCell colSpan={2} className="text-center py-12 text-gray-500 italic">No activity logs found</TableCell></TableRow>
              )}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
