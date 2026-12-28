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
