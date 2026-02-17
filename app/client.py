import requests
import logging
from config import BINANCE_API_KEY, BINANCE_SECRET_KEY, BASE_URL
from .utils import generate_signature, get_timestamp
from .exceptions import BinanceAPIException

class BinanceFuturesClient:

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": BINANCE_API_KEY
        })

    def place_order(self, symbol: str, side: str,
                    order_type: str, quantity: float,
                    price: float = None):

        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": get_timestamp()
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        signature = generate_signature(BINANCE_SECRET_KEY, params)
        params["signature"] = signature

        try:
            logging.info(f"Sending order request: {params}")
            response = self.session.post(url, params=params)
            logging.info(f"Response: {response.text}")

            if response.status_code != 200:
                raise BinanceAPIException(response.text)

            return response.json()

        except requests.RequestException as e:
            logging.error(f"Network error: {str(e)}")
            raise BinanceAPIException(str(e))
