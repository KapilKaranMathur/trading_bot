"""
Order placement module for Binance Futures Testnet.

Provides functions to place MARKET and LIMIT orders via the Binance
Futures API.  All Binance-specific exceptions are caught, logged, and
re-raised as clean RuntimeError instances so callers never need to
import binance exception classes directly.
"""

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import get_logger

logger = get_logger("orders")


def _extract_response(raw: dict) -> dict:
    """
    Extract a standardised subset of fields from a raw Binance order response.

    Args:
        raw: The full JSON response dict returned by the Binance API.

    Returns:
        A dict containing: orderId, status, executedQty, avgPrice,
        symbol, side, type.
    """
    return {
        "orderId": raw.get("orderId"),
        "status": raw.get("status"),
        "executedQty": raw.get("executedQty", "0.00"),
        "avgPrice": raw.get("avgPrice", "0.00"),
        "symbol": raw.get("symbol"),
        "side": raw.get("side"),
        "type": raw.get("type"),
    }


def place_market_order(client, symbol: str, side: str, quantity: float) -> dict:
    """
    Place a MARKET order on Binance Futures Testnet.

    Args:
        client:   An initialised binance.client.Client instance.
        symbol:   Trading pair (e.g. 'BTCUSDT').
        side:     'BUY' or 'SELL'.
        quantity: Order quantity.

    Returns:
        A dict with keys: orderId, status, executedQty, avgPrice,
        symbol, side, type.

    Raises:
        RuntimeError: If the Binance API returns an error or the
                      request fails entirely.
    """
    logger.info(
        "Placing MARKET %s order: symbol=%s, quantity=%s",
        side, symbol, quantity,
    )

    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
        )
        logger.info("MARKET order raw response: %s", response)
        return _extract_response(response)

    except BinanceAPIException as exc:
        logger.error(
            "BinanceAPIException while placing MARKET order: "
            "status_code=%s, message=%s",
            exc.status_code, exc.message,
        )
        raise RuntimeError(
            f"Binance API error [{exc.status_code}]: {exc.message}"
        ) from exc

    except BinanceRequestException as exc:
        logger.error(
            "BinanceRequestException while placing MARKET order: %s", exc,
        )
        raise RuntimeError(
            f"Binance request failed: {exc}"
        ) from exc


def place_limit_order(
    client, symbol: str, side: str, quantity: float, price: float
) -> dict:
    """
    Place a LIMIT order on Binance Futures Testnet.

    Args:
        client:   An initialised binance.client.Client instance.
        symbol:   Trading pair (e.g. 'BTCUSDT').
        side:     'BUY' or 'SELL'.
        quantity: Order quantity.
        price:    Limit price.

    Returns:
        A dict with keys: orderId, status, executedQty, avgPrice,
        symbol, side, type.

    Raises:
        RuntimeError: If the Binance API returns an error or the
                      request fails entirely.
    """
    logger.info(
        "Placing LIMIT %s order: symbol=%s, quantity=%s, price=%s",
        side, symbol, quantity, price,
    )

    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=str(price),
            timeInForce="GTC",
        )
        logger.info("LIMIT order raw response: %s", response)
        return _extract_response(response)

    except BinanceAPIException as exc:
        logger.error(
            "BinanceAPIException while placing LIMIT order: "
            "status_code=%s, message=%s",
            exc.status_code, exc.message,
        )
        raise RuntimeError(
            f"Binance API error [{exc.status_code}]: {exc.message}"
        ) from exc

    except BinanceRequestException as exc:
        logger.error(
            "BinanceRequestException while placing LIMIT order: %s", exc,
        )
        raise RuntimeError(
            f"Binance request failed: {exc}"
        ) from exc
