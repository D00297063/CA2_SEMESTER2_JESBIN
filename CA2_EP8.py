"""
Test EP Partition: 15% Discount for orders $200 or more - typical value
"""

import pytest
from discounts import calculate_discount


def test_ep_fifteen_percent_discount_typical_mid_range():
    """
    EP Test Case 8: 15% Discount Partition
    - Equivalence Class: Orders >= $200 (15% discount)
    - Input: 500 (typical mid-range value in partition)
    - Expected: 425.00 (500 * 0.85)
    - Rationale: Tests typical representative value in 15% discount equivalence class
    """
    result = calculate_discount(500)
    assert result == 425.00
