"""
Test EP Partition: 10% Discount for orders $100-$199.99 - typical value
"""

import pytest
from discounts import calculate_discount


def test_ep_ten_percent_discount_typical_mid_range():
    """
    EP Test Case 6: 10% Discount Partition
    - Equivalence Class: Orders $100-$199.99 (10% discount)
    - Input: 150 (typical mid-range value in partition)
    - Expected: 135.00 (150 * 0.90)
    - Rationale: Tests typical representative value in 10% discount equivalence class
    """
    result = calculate_discount(150)
    assert result == 135.00