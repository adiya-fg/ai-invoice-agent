from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel


class LineItem(BaseModel):
    description: str
    amount: int
    quantity: Decimal | None = None
    unit_price: Decimal | None = None
    tax_rate: Literal[8, 10] | None = None
    is_reduced_rate: bool = False


class TaxSummary(BaseModel):
    subtotal: int | None = None
    tax_amount: int | None = None
    tax_rate: Literal[8, 10]


class Invoice(BaseModel):
    issuer_name: str | None = None
    registration_number: str | None = None
    invoice_number: str | None = None
    issue_date: date | None = None
    total: int | None = None
    transaction_date: date | None = None
    due_date: date | None = None
    recipient: str | None = None
    po_number: str | None = None
    bank_account: str | None = None
    line_items: list[LineItem] = []
    tax_summaries: list[TaxSummary] = []


class PurchaseOrder(BaseModel):
    po_number: str
    vendor: str
    order_date: date
    total: int
    line_items: list[LineItem] = []
