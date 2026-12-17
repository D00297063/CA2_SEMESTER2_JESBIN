"""
Test BVA: Boundary at $10,000 (maximum valid amount)
"""

import pytest
from discount import calculate_discount


def test_bva_boundary_at_max_ten_thousand():
    """
    BVA Test Case 19: Maximum Valid Boundary
    - Boundary: $10,000 (upper boundary value)
    - Input: 10000 (exact maximum valid amount)
    - Expected: 8500.00 (15% discount applied)
    - Rationale: Tests exact boundary value at maximum valid amount
    """
    result = calculate_discount(10000)
    assert result == 8500.00
