"""
Test BVA: Boundary at $50 - just below transition
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_just_below_fifty():
    """
    BVA Test Case 14: Discount Transition Boundary (Adjacent)
    - Boundary: $50 (testing value just below transition)
    - Input: 49.99 (just below $50 boundary)
    - Expected: 49.99 (0% discount still applies)
    - Rationale: Tests adjacent value just below transition boundary
    """
    result = calculate_discount(49.99)
    assert result == 49.99
