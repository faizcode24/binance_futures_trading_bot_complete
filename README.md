# Binance Futures Testnet Trading Bot

## Overview
CLI-based trading bot for Binance Futures Testnet (USDT-M).
Supports MARKET and LIMIT orders for BUY and SELL.

---

## Setup

1. Extract the zip
2. Create virtual environment:
   python -m venv venv
   source venv/bin/activate  (Mac/Linux)
   venv\Scripts\activate     (Windows)

3. Install dependencies:
   pip install -r requirements.txt

4. Create `.env` file:
   BINANCE_API_KEY=your_key
   BINANCE_SECRET_KEY=your_secret

---

## Run Examples

### MARKET Order
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

---

## Assumptions
- Using Binance Futures Testnet only
- Testnet API keys are required
- Sufficient test USDT balance available

---

## Logs
Logs stored in:
logs/trading.log

Includes:
- One MARKET order example
- One LIMIT order example
