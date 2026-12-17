"""
Test EP Partition: Invalid Input - Non-numeric type
"""

import pytest
from discounts import calculate_discount


def test_ep_invalid_non_numeric_string_type():
    """
    EP Test Case 10: Invalid Input Partition
    - Equivalence Class: Non-numeric types (invalid input)
    - Input: "100" (string instead of numeric)
    - Expected: None (invalid input)
    - Rationale: Tests non-numeric type in invalid input equivalence class
    """
    result = calculate_discount("100")
    assert result is None
