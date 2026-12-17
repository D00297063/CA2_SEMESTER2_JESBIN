"""
Test BVA: Boundary at $0 (minimum valid amount)
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_at_zero_minimum():
    """
    BVA Test Case 11: Minimum Valid Boundary
    - Boundary: $0 (lower boundary value)
    - Input: 0
    - Expected: 0.00
    - Rationale: Tests exact boundary value at minimum valid amount
    """
    result = calculate_discount(0)
    assert result == 0.00
