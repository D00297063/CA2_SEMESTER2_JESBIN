"""
Test EP Partition: No Discount for orders below $50 - typical value
"""

import pytest
from discount import calculate_discount


def test_ep_no_discount_typical_mid_range():
    """
    EP Test Case 2: No Discount Partition
    - Equivalence Class: Orders < $50 (0% discount)
    - Input: 25 (typical mid-range value in partition)
    - Expected: 25.00 (no discount applied)
    - Rationale: Tests typical representative value in no-discount equivalence class
    """
    result = calculate_discount(25)
    assert result == 25.00