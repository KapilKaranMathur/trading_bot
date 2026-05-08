# Binance Futures Testnet Trading Bot

A production-quality CLI trading bot for placing **MARKET** and **LIMIT** orders on the Binance Futures Testnet. Built with Python, `python-binance`, and `click`.

---

## 📋 Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
# venv\Scripts\activate    # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder values with your **Binance Futures Testnet** keys:

```
BINANCE_API_KEY=your_actual_testnet_api_key
BINANCE_API_SECRET=your_actual_testnet_api_secret
```

### 5. Get Binance Testnet API keys

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in (or register) with a GitHub account.
3. Navigate to **API Key** and generate a new key pair.
4. Copy the key and secret into your `.env` file.

---

## 🚀 Usage

### Market Buy Order

```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Sell Order

```bash
python cli.py place-order --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 4000
```

### Error Case — Missing price for LIMIT order

```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01
# ❌ Validation error: Price is required for LIMIT orders.
```

---

## 📁 Project Structure

```
trading_bot/
├── cli.py                  # CLI entry-point (click)
├── .env.example            # Template for API credentials
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── logs/
│   ├── .gitkeep            # Keeps the logs/ dir in git
│   └── trading_bot.log     # Created at runtime
└── bot/
    ├── __init__.py          # Package marker
    ├── client.py            # BinanceClient wrapper (testnet)
    ├── orders.py            # place_market_order / place_limit_order
    ├── validators.py        # Input validation (no API deps)
    └── logging_config.py    # Dual file + console logging setup
```

| Module             | Responsibility                                      |
| ------------------ | --------------------------------------------------- |
| `cli.py`           | User-facing CLI. Delegates to validators & orders.  |
| `bot/client.py`    | Wraps python-binance with testnet configuration.    |
| `bot/orders.py`    | Places orders and translates Binance exceptions.    |
| `bot/validators.py`| Pure input validation — zero external dependencies. |
| `bot/logging_config.py` | Configures file + console logging.             |

---

## 🧠 Assumptions

1. **Testnet only** — The bot is hardcoded to use `https://testnet.binancefuture.com`. It is **not** intended for real trading.
2. **Futures, not Spot** — All orders are placed via the Futures API (`futures_create_order`).
3. **No position management** — The bot places individual orders; it does not track open positions, PnL, or manage stop-losses.
4. **GTC for LIMIT orders** — LIMIT orders default to `timeInForce='GTC'` (Good Till Cancelled).
5. **Symbol format** — Symbols must be plain uppercase alphabetic strings (e.g. `BTCUSDT`). No validation against the exchange's symbol list is performed.
6. **Single-threaded** — The bot runs synchronously; no websocket streams or async loops are used.
7. **python-binance v1.0.19** — Pinned to a known-stable release for reproducibility.

---

## 📝 License

MIT
# trading_bot
