from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from invoice_agent.idp.schemas import Invoice, LineItem, PurchaseOrder, TaxSummary


def test_line_item_loads_all_fields():
    item = LineItem.model_validate(
        {
            "description": "Green tea",
            "amount": 1205,
            "quantity": "10",
            "unit_price": "120.5",
            "tax_rate": 8,
            "is_reduced_rate": True,
        }
    )
    assert item.description == "Green tea"
    assert item.amount == 1205
    assert item.unit_price == Decimal("120.5")
    assert item.tax_rate == 8
    assert item.is_reduced_rate is True
    assert item.quantity == Decimal(10)


def test_line_item_loads_from_dict():
    p = LineItem.model_validate({"description": "Books", "amount": 800})
    assert p.description == "Books"
    assert p.quantity is None
    assert p.unit_price is None
    assert p.tax_rate is None


def test_line_item_rejects_bad_amount():
    with pytest.raises(ValidationError):
        LineItem.model_validate({"description": "Books", "amount": "abc"})


def test_line_item_rejects_bad_quantity():
    with pytest.raises(ValidationError):
        LineItem.model_validate(
            {"description": "Books", "amount": 800, "quantity": "abc", "tax_rate": 8}
        )


def test_line_item_rejects_bad_tax_rate():
    with pytest.raises(ValidationError):
        LineItem.model_validate({"description": "Books", "amount": 800, "tax_rate": 5})


def test_tax_summary_loads_from_dict():
    # 1. Arrange: the input data
    data = {"tax_rate": 10, "subtotal": 250, "tax_amount": 25}

    # 2. Act: turn the dict into an object
    invoice_data = TaxSummary.model_validate(data)

    # 3. Assert: check every field
    assert invoice_data.tax_rate == 10
    assert invoice_data.subtotal == 250
    assert invoice_data.tax_amount == 25


def test_tax_summary_requires_tax_rate():
    with pytest.raises(ValidationError):
        TaxSummary.model_validate({"subtotal": 200, "tax_amount": 10})


def test_invoice_loads_from_dict():
    invoice = Invoice.model_validate(
        {
            "issuer_name": "Adiya",
            "registration_number": "T1234567890123",
            "invoice_number": "AD2626",
            "issue_date": "2026-12-27",
            "total": 16400,
            "transaction_date": "2026-12-27",
            "due_date": "2026-12-28",
            "recipient": "companyA",
            "po_number": "PO261227",
            "bank_account": "bnk19202122",
            "line_items": [
                {"description": "Books", "amount": 10000, "tax_rate": 10},
                {"description": "Clothes", "amount": 5000, "tax_rate": 8},
            ],
            "tax_summaries": [
                {"tax_rate": 10, "subtotal": 10000, "tax_amount": 1000},
                {"tax_rate": 8, "subtotal": 5000, "tax_amount": 400},
            ],
        }
    )
    assert invoice.issuer_name == "Adiya"
    assert invoice.registration_number == "T1234567890123"
    assert invoice.invoice_number == "AD2626"
    assert invoice.issue_date == date(2026, 12, 27)
    assert invoice.total == 16400
    assert len(invoice.line_items) == 2
    assert len(invoice.tax_summaries) == 2
    assert invoice.line_items[0].amount == 10000
    assert invoice.line_items[1].amount == 5000
    assert invoice.tax_summaries[0].tax_amount == 1000
    assert invoice.tax_summaries[1].tax_amount == 400
    assert invoice.transaction_date == date(2026, 12, 27)
    assert invoice.due_date == date(2026, 12, 28)
    assert invoice.recipient == "companyA"
    assert invoice.po_number == "PO261227"
    assert invoice.bank_account == "bnk19202122"


def test_invoice_loads_without_registration_number():
    invoice = Invoice.model_validate(
        {
            "issuer_name": "Adiya",
            "invoice_number": "AD2626",
            "issue_date": "2026-12-27",
            "total": 10000,
        }
    )
    assert invoice.registration_number is None


def test_invoice_rejects_bad_line_item():
    with pytest.raises(ValidationError):
        Invoice.model_validate(
            {
                "line_items": [
                    {"description": "Books", "amount": 100},
                    {"description": "Books", "amount": "abc"},
                ]
            }
        )


def test_purchase_order_loads_from_dict():
    po = PurchaseOrder.model_validate(
        {
            "po_number": "PO123456",
            "vendor": "Apple",
            "order_date": date(2026, 12, 28),
            "total": 16400,
            "line_items": [
                {"description": "Books", "amount": 10000, "tax_rate": 10},
                {"description": "Clothes", "amount": 5000, "tax_rate": 8},
            ],
        }
    )
    assert po.po_number == "PO123456"
    assert po.vendor == "Apple"
    assert po.order_date == date(2026, 12, 28)
    assert po.total == 16400
    assert po.po_number == "PO123456"
    assert len(po.line_items) == 2
    assert po.line_items[0].amount == 10000
    assert po.line_items[1].amount == 5000


def test_purchase_order_requires_po_number():
    with pytest.raises(ValidationError):
        PurchaseOrder.model_validate(
            {
                "vendor": "Apple",
                "order_date": date(2026, 12, 28),
                "total": 16400,
                "line_items": [
                    {"description": "Books", "amount": 10000, "tax_rate": 10},
                    {"description": "Clothes", "amount": 5000, "tax_rate": 8},
                ],
            }
        )
