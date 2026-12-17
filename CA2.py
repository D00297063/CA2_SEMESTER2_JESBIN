"""
Test EP Partition: No Discount for orders below $50
"""

import pytest
from discounts import calculate_discount


def test_ep_no_discount_minimum_valid_amount():
    """
    EP Test Case 1: No Discount Partition
    - Equivalence Class: Orders < $50 (0% discount)
    - Input: 0 (minimum valid amount)
    - Expected: 0.00 (no discount applied)
    - Rationale: Tests lower boundary of no-discount equivalence class
    """
    result = calculate_discount(0)
    assert result == 0.00