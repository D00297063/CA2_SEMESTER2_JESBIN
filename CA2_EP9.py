"""
Test EP Partition: Invalid Input - Negative values
"""

import pytest
from discounts import calculate_discount


def test_ep_invalid_negative_amount():
    """
    EP Test Case 9: Invalid Input Partition
    - Equivalence Class: Negative values (invalid input)
    - Input: -10 (negative amount)
    - Expected: None (invalid input)
    - Rationale: Tests negative value in invalid input equivalence class
    """
    result = calculate_discount(-10)
    assert result is None
