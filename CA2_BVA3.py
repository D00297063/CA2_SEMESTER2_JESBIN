"""
Test BVA: Boundary at $50 (transition from 0% to 5% discount)
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_at_fifty_exact():
    """
    BVA Test Case 13: Discount Transition Boundary
    - Boundary: $50 (transition point from 0% to 5% discount)
    - Input: 50 (exact boundary value)
    - Expected: 47.50 (5% discount applied)
    - Rationale: Tests exact boundary value where discount tier changes
    """
    result = calculate_discount(50)
    assert result == 47.50
