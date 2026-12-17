"""
Test EP Partition: 10% Discount for orders $100-$199.99
"""

import pytest
from discounts import calculate_discount


def test_ep_ten_percent_discount_lower_boundary():
    """
    EP Test Case 5: 10% Discount Partition
    - Equivalence Class: Orders $100-$199.99 (10% discount)
    - Input: 100 (lower boundary value)
    - Expected: 90.00 (100 * 0.90)
    - Rationale: Tests lower boundary of 10% discount equivalence class
    """
    result = calculate_discount(100)
    assert result == 90.00
