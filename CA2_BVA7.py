"""
Test BVA: Boundary at $200 (transition from 10% to 15% discount)
"""

import pytest
from discount import calculate_discount


def test_bva_boundary_at_twohundred_exact():
    """
    BVA Test Case 17: Discount Transition Boundary
    - Boundary: $200 (transition point from 10% to 15% discount)
    - Input: 200 (exact boundary value)
    - Expected: 170.00 (15% discount applied)
    - Rationale: Tests exact boundary value where discount tier increases to max
    """
    result = calculate_discount(200)
    assert result == 170.00
