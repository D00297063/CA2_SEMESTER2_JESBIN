"""
Test EP Partition: 15% Discount for orders $200 or more
"""

import pytest
from discounts import calculate_discount


def test_ep_fifteen_percent_discount_at_threshold():
    """
    EP Test Case 7: 15% Discount Partition
    - Equivalence Class: Orders >= $200 (15% discount)
    - Input: 200 (lower boundary value)
    - Expected: 170.00 (200 * 0.85)
    - Rationale: Tests lower boundary of 15% discount equivalence class
    """
    result = calculate_discount(200)
    assert result == 170.00
