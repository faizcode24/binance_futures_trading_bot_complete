import argparse
import logging
import os
from app.client import BinanceFuturesClient
from app.exceptions import InvalidInputException, BinanceAPIException

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/trading.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def validate_input(args):
    if args.side not in ["BUY", "SELL"]:
        raise InvalidInputException("Side must be BUY or SELL")
    if args.type not in ["MARKET", "LIMIT"]:
        raise InvalidInputException("Order type must be MARKET or LIMIT")
    if args.quantity <= 0:
        raise InvalidInputException("Quantity must be positive")
    if args.type == "LIMIT" and args.price is None:
        raise InvalidInputException("Price is required for LIMIT orders")

def print_summary(args):
    print("\n===== ORDER REQUEST SUMMARY =====")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")
    if args.type == "LIMIT":
        print(f"Price    : {args.price}")
    print("=================================\n")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()

    try:
        validate_input(args)
        print_summary(args)

        client = BinanceFuturesClient()

        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("===== ORDER RESPONSE =====")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
        print("==========================")
        print("\n✅ Order placed successfully!")

    except InvalidInputException as e:
        print(f"❌ Invalid input: {e}")
        logging.error(str(e))

    except BinanceAPIException as e:
        print(f"❌ API Error: {e}")
        logging.error(str(e))

    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        logging.exception(str(e))

if __name__ == "__main__":
    main()
