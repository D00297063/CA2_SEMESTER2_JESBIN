"""
Test BVA: Boundary at $100 (transition from 5% to 10% discount)
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_at_hundred_exact():
    """
    BVA Test Case 15: Discount Transition Boundary
    - Boundary: $100 (transition point from 5% to 10% discount)
    - Input: 100 (exact boundary value)
    - Expected: 90.00 (10% discount applied)
    - Rationale: Tests exact boundary value where discount tier increases
    """
    result = calculate_discount(100)
    assert result == 90.00
