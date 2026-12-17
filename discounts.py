"""
Discount calculation module for festive season merch shop.

Rules:
- Orders below $50: no discount (0%)
- Orders $50-$99.99: 5% discount
- Orders $100-$199.99: 10% discount
- Orders $200+: 15% discount

Requirements:
- Order value must be numeric
- Values must be between $0 and $10,000
- Returned price rounded to 2 decimal places
- Invalid input returns None
"""


def calculate_discount(order_value):
    """Calculate final price after applying discount based on order value."""
    if isinstance(order_value, bool):
        return None
    
    if not isinstance(order_value, (int, float)):
        return None
    
    if order_value < 0 or order_value > 10000:
        return None
    
    if order_value < 50:
        discount = 0
    elif order_value < 100:
        discount = 0.05
    elif order_value < 200:
        discount = 0.10
    else:
        discount = 0.15
    
    final_price = order_value * (1 - discount)
    return round(final_price, 2)
