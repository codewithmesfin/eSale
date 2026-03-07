import pytest
from app.tasks.invoices import generate_invoice_pdf, generate_invoice_batch, calculate_invoice_totals
from app.tasks.stock import recalculate_stock, adjust_stock, transfer_stock, check_low_stock, generate_cycle_count_report
from app.tasks.einvoice import submit_einvoice, submit_einvoice_batch, sign_invoice, cancel_einvoice, sync_einvoice_status, refresh_einvoice_token


def test_generate_invoice_pdf():
    """Test invoice PDF generation task"""
    result = generate_invoice_pdf("inv-001")
    assert result["status"] == "completed"
    assert result["invoice_id"] == "inv-001"
    assert "pdf_url" in result


def test_generate_invoice_batch():
    """Test batch invoice PDF generation"""
    invoice_ids = ["inv-001", "inv-002", "inv-003"]
    result = generate_invoice_batch(invoice_ids)
    assert result["status"] == "batch_completed"
    assert result["processed"] == 3
    assert len(result["results"]) == 3


def test_calculate_invoice_totals():
    """Test invoice totals calculation"""
    result = calculate_invoice_totals("inv-001")
    assert result["status"] == "totals_calculated"
    assert result["invoice_id"] == "inv-001"


def test_recalculate_stock():
    """Test stock recalculation task"""
    result = recalculate_stock("item-001")
    assert result["status"] == "recalculated"
    assert result["item_id"] == "item-001"


def test_adjust_stock():
    """Test stock adjustment task"""
    result = adjust_stock(
        tenant_id="tenant-001",
        item_id="item-001",
        warehouse_id="warehouse-001",
        quantity=100,
        reason="Cycle count adjustment"
    )
    assert result["status"] == "adjusted"
    assert result["quantity"] == 100


def test_transfer_stock():
    """Test stock transfer between warehouses"""
    result = transfer_stock(
        tenant_id="tenant-001",
        item_id="item-001",
        from_warehouse="warehouse-001",
        to_warehouse="warehouse-002",
        quantity=50
    )
    assert result["status"] == "transferred"
    assert result["quantity"] == 50


def test_check_low_stock():
    """Test low stock check task"""
    result = check_low_stock(threshold=10)
    assert result["status"] == "completed"
    assert result["threshold"] == 10


def test_generate_cycle_count():
    """Test cycle count report generation"""
    result = generate_cycle_count_report(warehouse_id="warehouse-001")
    assert result["status"] == "report_generated"
    assert result["warehouse_id"] == "warehouse-001"


def test_submit_einvoice():
    """Test eInvoice submission task"""
    result = submit_einvoice("inv-001", "tenant-001")
    assert result["status"] == "submitted"
    assert result["invoice_id"] == "inv-001"
    assert "irn" in result


def test_submit_einvoice_batch():
    """Test batch eInvoice submission"""
    invoice_ids = ["inv-001", "inv-002"]
    result = submit_einvoice_batch(invoice_ids, "tenant-001")
    assert result["status"] == "batch_completed"
    assert result["processed"] == 2


def test_sign_invoice():
    """Test invoice signing task"""
    invoice_data = {"invoice_id": "inv-001", "amount": 100.00}
    result = sign_invoice(invoice_data)
    assert result["status"] == "signed"
    assert "signature" in result


def test_cancel_einvoice():
    """Test eInvoice cancellation"""
    result = cancel_einvoice("inv-001", "Wrong customer", "tenant-001")
    assert result["status"] == "cancelled"
    assert result["reason"] == "Wrong customer"


def test_sync_einvoice_status():
    """Test eInvoice status sync"""
    result = sync_einvoice_status("inv-001")
    assert result["status"] == "synced"
    assert result["government_status"] == "ACCEPTED"


def test_refresh_einvoice_token():
    """Test eInvoice token refresh"""
    result = refresh_einvoice_token("tenant-001")
    assert result["status"] == "token_refreshed"
    assert result["tenant_id"] == "tenant-001"
