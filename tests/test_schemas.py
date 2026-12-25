from decimal import Decimal

import pytest
from pydantic import ValidationError

from invoice_agent.idp.schemas import LineItem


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


def test_line_item_rejects_bad_amount():
    with pytest.raises(ValidationError):
        LineItem.model_validate({"description": "Books", "amount": "abc"})


def test_line_item_rejects_bad_quantity():
    with pytest.raises(ValidationError):
        LineItem.model_validate({"description": "Books", "amount": 800, "quantity": "abc"})


def test_line_item_rejects_bad_tax_rate():
    with pytest.raises(ValidationError):
        LineItem.model_validate({"description": "Books", "amount": 800, "tax_rate": 5})
