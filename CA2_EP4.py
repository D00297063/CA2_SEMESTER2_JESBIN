"""
Test EP Partition: 5% Discount for orders $50-$99.99 - typical value
"""

import pytest
from discounts import calculate_discount


def test_ep_five_percent_discount_typical_mid_range():
    """
    EP Test Case 4: 5% Discount Partition
    - Equivalence Class: Orders $50-$99.99 (5% discount)
    - Input: 75 (typical mid-range value in partition)
    - Expected: 71.25 (75 * 0.95)
    - Rationale: Tests typical representative value in 5% discount equivalence class
    """
    result = calculate_discount(75)
    assert result == 71.25
