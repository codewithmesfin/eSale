from celery import Task
from .celery_app import celery_app
from app.core.logging import logger
import time
import json
from datetime import datetime


class InvoiceTask(Task):
    """Base class for invoice-related tasks with error handling"""
    autoretry_for = (Exception,)
    retry_backoff = True
    retry_kwargs = {'max_retries': 3}


@celery_app.task(name='app.tasks.invoices.generate', base=InvoiceTask)
def generate_invoice_pdf(invoice_id: str):
    """
    Generate PDF for an invoice asynchronously.
    This is a long-running task that creates invoice PDF documents.
    """
    logger.info(f"Starting PDF generation for invoice {invoice_id}")
    
    # Simulate PDF generation work
    time.sleep(2)  # In production, this would be actual PDF generation
    
    result = {
        "status": "completed",
        "invoice_id": invoice_id,
        "pdf_url": f"/api/v1/invoices/{invoice_id}/pdf",
        "generated_at": datetime.utcnow().isoformat()
    }
    
    logger.info(f"PDF generation completed for invoice {invoice_id}")
    return result


@celery_app.task(name='app.tasks.invoices.generate_batch')
def generate_invoice_batch(invoice_ids: list):
    """
    Generate PDFs for multiple invoices in batch.
    """
    logger.info(f"Starting batch PDF generation for {len(invoice_ids)} invoices")
    
    results = []
    for invoice_id in invoice_ids:
        try:
            # Simulate processing
            results.append({
                "invoice_id": invoice_id,
                "status": "completed"
            })
        except Exception as e:
            logger.error(f"Error generating PDF for invoice {invoice_id}: {str(e)}")
            results.append({
                "invoice_id": invoice_id,
                "status": "failed",
                "error": str(e)
            })
    
    return {
        "status": "batch_completed",
        "processed": len(results),
        "results": results
    }


@celery_app.task(name='app.tasks.invoices.calculate_totals')
def calculate_invoice_totals(invoice_id: str):
    """
    Recalculate invoice totals (subtotal, tax, discounts).
    Useful when item prices change after invoice creation.
    """
    logger.info(f"Calculating totals for invoice {invoice_id}")
    
    # In production, this would query the database and recalculate
    # based on current item prices and tax rates
    
    return {
        "invoice_id": invoice_id,
        "status": "totals_calculated",
        "timestamp": datetime.utcnow().isoformat()
    }
