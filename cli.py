"""
CLI entry-point for the Binance Futures Testnet Trading Bot.

Usage:
    python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
"""

from __future__ import annotations

import sys

import click

from bot.client import BinanceClient
from bot.logging_config import get_logger
from bot.orders import place_limit_order, place_market_order
from bot.validators import validate_order_inputs

logger = get_logger("cli")

BANNER = """
╔══════════════════════════════════════════════════╗
║   === Binance Futures Testnet Trading Bot ===    ║
╚══════════════════════════════════════════════════╝
"""


@click.group()
def cli():
    """Binance Futures Testnet Trading Bot CLI."""
    pass


@cli.command("place-order")
@click.option("--symbol", required=True, type=str, help="Trading pair e.g. BTCUSDT")
@click.option("--side", required=True, type=str, help="BUY or SELL")
@click.option("--type", "order_type", required=True, type=str, help="MARKET or LIMIT")
@click.option("--quantity", required=True, type=float, help="Order quantity")
@click.option("--price", default=None, type=float, help="Price (required for LIMIT)")
def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float | None):
    """
    Place a futures order on the Binance Testnet.

    Validates inputs, displays an order summary, then submits the order
    via the Binance Futures API and prints the result.
    """
    # ── Banner ──────────────────────────────────────────────
    click.echo(BANNER)
    logger.info("CLI invoked: symbol=%s side=%s type=%s qty=%s price=%s",
                symbol, side, order_type, quantity, price)

    # ── Validate ────────────────────────────────────────────
    try:
        symbol, side, order_type, quantity, price = validate_order_inputs(
            symbol, side, order_type, quantity, price
        )
    except ValueError as exc:
        click.secho(f"\n❌ Validation error: {exc}", fg="red", bold=True)
        logger.error("Validation failed: %s", exc)
        sys.exit(1)

    # ── Order summary table ─────────────────────────────────
    price_display = str(price) if price is not None else "—"
    click.echo("\n┌──────────────────────────────────────────────┐")
    click.echo("│              📋  Order Summary               │")
    click.echo("├──────────┬───────┬────────┬────────┬─────────┤")
    click.echo("│  Symbol  │ Side  │  Type  │  Qty   │  Price  │")
    click.echo("├──────────┼───────┼────────┼────────┼─────────┤")
    click.echo(
        f"│ {symbol:<8} │ {side:<5} │ {order_type:<6} │ {quantity:<6} │ {price_display:<7} │"
    )
    click.echo("└──────────┴───────┴────────┴────────┴─────────┘\n")

    logger.info("Order summary — Symbol: %s | Side: %s | Type: %s | Qty: %s | Price: %s",
                symbol, side, order_type, quantity, price_display)

    # ── Connect & place order ───────────────────────────────
    try:
        binance = BinanceClient()
        client = binance.get_client()

        if order_type == "MARKET":
            result = place_market_order(client, symbol, side, quantity)
        else:
            result = place_limit_order(client, symbol, side, quantity, price)

    except (EnvironmentError, ConnectionError) as exc:
        click.secho(f"\n❌ Connection error: {exc}", fg="red", bold=True)
        logger.error("Connection error: %s", exc)
        sys.exit(1)

    except RuntimeError as exc:
        click.secho(f"\n❌ Order failed: {exc}", fg="red", bold=True)
        logger.error("Order failed: %s", exc)
        sys.exit(1)

    # ── Success output ──────────────────────────────────────
    click.secho("\n✅ Order placed successfully!", fg="green", bold=True)
    click.echo(f"   Order ID   : {result['orderId']}")
    click.echo(f"   Status     : {result['status']}")
    click.echo(f"   Executed   : {result['executedQty']}")
    click.echo(f"   Avg Price  : {result['avgPrice']}")
    click.echo()

    logger.info(
        "Order placed successfully — ID: %s | Status: %s | Executed: %s | AvgPrice: %s",
        result["orderId"], result["status"],
        result["executedQty"], result["avgPrice"],
    )


if __name__ == "__main__":
    cli()
