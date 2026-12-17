"""
Test BVA: Boundary at $10,000 - just above maximum (invalid)
"""

import pytest
from discount import calculate_discount


def test_bva_boundary_exceeds_max_just_above():
    """
    BVA Test Case 20: Maximum Valid Boundary (Adjacent Invalid)
    - Boundary: $10,000 (testing value just above maximum)
    - Input: 10000.01 (exceeds maximum valid amount)
    - Expected: None (invalid input - exceeds upper boundary)
    - Rationale: Tests adjacent value just above upper boundary
    """
    result = calculate_discount(10000.01)
    assert result is None
