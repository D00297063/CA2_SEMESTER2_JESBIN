"""
Test BVA: Boundary at $200 - just below transition
"""

import pytest
from discount import calculate_discount


def test_bva_boundary_just_below_twohundred():
    """
    BVA Test Case 18: Discount Transition Boundary (Adjacent)
    - Boundary: $200 (testing value just below transition)
    - Input: 199.99 (just below $200 boundary)
    - Expected: 179.99 (10% discount still applies)
    - Rationale: Tests adjacent value just below transition boundary
    """
    result = calculate_discount(199.99)
    assert result == 179.99
