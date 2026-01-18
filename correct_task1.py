from decimal import Decimal, InvalidOperation
from typing import List, Dict, Any, Optional

CANCELLED_STATUS = "cancelled"

def average_order_value(orders: List[Dict[str, Any]]) -> Optional[Decimal]:
    """
    Calculate the average order value for non-cancelled orders.

    This function is strict and intended for backend business logic:
    - Orders must be dictionaries with `status` and `amount` fields.
    - Cancelled orders are excluded from both sum and count.
    - Monetary values use Decimal for precision.
    - If no active orders exist, `None` is returned.

    Args:
        orders: A list of order objects containing `status` and `amount`.

    Returns:
        The average order value as a Decimal, or None if no active orders exist.

    Raises:
        TypeError: If input types are invalid.
        KeyError: If required order fields are missing.
        ValueError: If order amounts are negative or invalid..
    """
    if not isinstance(orders, list):
        raise TypeError("orders must be a list")
    
    total = Decimal(0)
    valid_count = 0

    for idx,order in enumerate(orders):
        #validate order type
        if not isinstance(order, dict):
            raise TypeError(f"order at index {idx} must be a dictionary")
        required_keys = ("status", "amount")
        missing = [k for k in required_keys if k not in order]
        if missing:
            raise KeyError(f"order at index {idx} missing keys: {missing}")
        status = order["status"]
        amount = order["amount"]
        if status == CANCELLED_STATUS:
            continue

        try:
            amount_decimal = Decimal(amount)
        except (InvalidOperation, ValueError):
            raise ValueError(f"Invalid amount value at index {idx}: {amount}")
        
        if amount_decimal < 0:
            raise ValueError(f"amount at index {idx} must be non-negative")
        total += amount_decimal
        valid_count += 1

    if valid_count == 0:
        return None
    return total / valid_count
