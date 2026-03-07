from celery import Celery
from celery.schedules import crontab
from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    'esales',
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

celery_app.conf.task_routes = {
    'app.tasks.invoices.*': {'queue': 'invoices'},
    'app.tasks.stock.*': {'queue': 'stock'},
    'app.tasks.einvoice.*': {'queue': 'einvoice'},
}

# Periodic tasks (Celery Beat schedule)
celery_app.conf.beat_schedule = {
    # Daily low stock check
    'check-low-stock-daily': {
        'task': 'app.tasks.stock.low_stock_check',
        'schedule': crontab(hour=8, minute=0),  # Daily at 8 AM
        'kwargs': {'threshold': 10},
    },
    
    # Weekly cycle count report
    'generate-cycle-count-weekly': {
        'task': 'app.tasks.stock.cycle_count',
        'schedule': crontab(hour=6, minute=0, day_of_week='monday'),  # Monday at 6 AM
    },
    
    # Daily eInvoice token refresh
    'refresh-einvoice-token-daily': {
        'task': 'app.tasks.einvoice.refresh_token',
        'schedule': crontab(hour=0, minute=0),  # Daily at midnight
    },
    
    # Hourly eInvoice status sync
    'sync-einvoice-status-hourly': {
        'task': 'app.tasks.einvoice.sync_status',
        'schedule': crontab(minute=0),  # Every hour
    },
    
    # Daily sales report generation
    'generate-daily-sales-report': {
        'task': 'app.tasks.invoices.calculate_totals',
        'schedule': crontab(hour=23, minute=0),  # Daily at 11 PM
    },
}
