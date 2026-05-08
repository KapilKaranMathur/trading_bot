"""
Binance Futures Testnet client wrapper.

Provides the BinanceClient class that:
  • Loads API credentials from environment variables
  • Initialises a python-binance Client pointing at the Futures testnet
  • Exposes a get_client() accessor for the underlying Client instance
"""

import os

from binance.client import Client
from dotenv import load_dotenv

from bot.logging_config import get_logger

logger = get_logger("client")

# Binance Futures testnet base URL
_FUTURES_TESTNET_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    """
    Wrapper around the python-binance Client configured for Futures testnet.

    Environment variables required:
        BINANCE_API_KEY    – Testnet API key
        BINANCE_API_SECRET – Testnet API secret
    """

    def __init__(self) -> None:
        """
        Initialise the Binance client.

        Loads credentials from a .env file (if present) and the
        environment, then creates a python-binance Client instance
        pointed at the Futures testnet.

        Raises:
            EnvironmentError: If API key or secret is missing.
            ConnectionError: If the initial connection to Binance fails.
        """
        load_dotenv()

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            logger.error("BINANCE_API_KEY and BINANCE_API_SECRET must be set in environment or .env file.")
            raise EnvironmentError(
                "Missing API credentials. Set BINANCE_API_KEY and "
                "BINANCE_API_SECRET in your .env file."
            )

        logger.info("Initialising Binance Futures testnet client...")
        logger.debug("Using testnet URL: %s", _FUTURES_TESTNET_URL)

        try:
            self._client = Client(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True,
            )
            # Override the futures base URL to the official testnet endpoint
            self._client.FUTURES_URL = _FUTURES_TESTNET_URL

            logger.info("Binance Futures testnet client initialised successfully.")
        except Exception as exc:
            logger.exception("Failed to connect to Binance Futures testnet.")
            raise ConnectionError(
                f"Could not connect to Binance Futures testnet: {exc}"
            ) from exc

    def get_client(self) -> Client:
        """
        Return the underlying python-binance Client instance.

        Returns:
            binance.client.Client configured for Futures testnet.
        """
        return self._client
