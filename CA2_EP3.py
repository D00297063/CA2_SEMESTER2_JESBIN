"""
Test EP Partition: 5% Discount for orders $50-$99.99
"""

import pytest
from discount import calculate_discount


def test_ep_five_percent_discount_lower_boundary():
    """
    EP Test Case 3: 5% Discount Partition
    - Equivalence Class: Orders $50-$99.99 (5% discount)
    - Input: 50 (lower boundary value)
    - Expected: 47.50 (50 * 0.95)
    - Rationale: Tests lower boundary of 5% discount equivalence class
    """
    result = calculate_discount(50)
    assert result == 47.50