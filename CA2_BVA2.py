"""
Test BVA: Boundary at $0 - just above minimum
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_just_above_zero():
    """
    BVA Test Case 12: Minimum Valid Boundary (Adjacent)
    - Boundary: $0 (testing value just above minimum)
    - Input: 0.01 (just above minimum)
    - Expected: 0.01
    - Rationale: Tests adjacent value just above lower boundary
    """
    result = calculate_discount(0.01)
    assert result == 0.01
