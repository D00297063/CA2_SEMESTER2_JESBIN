"""
Test BVA: Boundary at $100 - just below transition
"""

import pytest
from discounts import calculate_discount


def test_bva_boundary_just_below_hundred():
    """
    BVA Test Case 16: Discount Transition Boundary (Adjacent)
    - Boundary: $100 (testing value just below transition)
    - Input: 99.99 (just below $100 boundary)
    - Expected: 94.99 (5% discount still applies)
    - Rationale: Tests adjacent value just below transition boundary
    """
    result = calculate_discount(99.99)
    assert result == 94.99
