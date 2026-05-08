"""
Input validation for trading order parameters.

This module is intentionally standalone — it does NOT import from
client.py or orders.py so that validation logic stays decoupled from
any external API dependencies.

Exposes a single public function:
    validate_order_inputs(symbol, side, order_type, quantity, price)
"""

from __future__ import annotations

from typing import Optional, Tuple


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> tuple[str, str, str, float, float | None]:
    """
    Validate and normalise order input parameters.

    Args:
        symbol:     Trading pair (e.g. "BTCUSDT"). Must be non-empty.
        side:       "BUY" or "SELL" (case-insensitive).
        order_type: "MARKET" or "LIMIT" (case-insensitive).
        quantity:   Order quantity. Must be a positive number.
        price:      Required (positive float) for LIMIT orders;
                    must be None for MARKET orders.

    Returns:
        A tuple of (symbol, side, order_type, quantity, price) with all
        string values normalised to uppercase.

    Raises:
        ValueError: If any input fails validation, with a descriptive
                    human-readable message.
    """
    # --- Symbol ---
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g. 'BTCUSDT').")
    symbol = symbol.strip().upper()
    if not symbol.isalpha():
        raise ValueError(
            f"Symbol must contain only letters (got '{symbol}'). "
            "Example: BTCUSDT"
        )

    # --- Side ---
    if not side or not isinstance(side, str):
        raise ValueError("Side must be 'BUY' or 'SELL'.")
    side = side.strip().upper()
    if side not in ("BUY", "SELL"):
        raise ValueError(
            f"Side must be 'BUY' or 'SELL' (got '{side}')."
        )

    # --- Order type ---
    if not order_type or not isinstance(order_type, str):
        raise ValueError("Order type must be 'MARKET' or 'LIMIT'.")
    order_type = order_type.strip().upper()
    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError(
            f"Order type must be 'MARKET' or 'LIMIT' (got '{order_type}')."
        )

    # --- Quantity ---
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValueError(
            f"Quantity must be a positive number (got '{quantity}')."
        )
    if quantity <= 0:
        raise ValueError(
            f"Quantity must be greater than zero (got {quantity})."
        )

    # --- Price ---
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValueError(
                f"Price must be a positive number (got '{price}')."
            )
        if price <= 0:
            raise ValueError(
                f"Price must be greater than zero (got {price})."
            )
    elif order_type == "MARKET":
        if price is not None:
            raise ValueError(
                f"Price must not be specified for MARKET orders "
                f"(got price={price}). Remove the --price flag."
            )

    return symbol, side, order_type, quantity, price
