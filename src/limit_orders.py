import argparse
import sys
from utils import setup_logger, get_exchange, validate_inputs

# Initialize Logger
logger = setup_logger()

def place_limit_order(symbol, side, amount, price):
    """
    Executes a limit order on Binance Futures.
    Requires a specific price limit.
    """
    try:
        # 1. Setup Connection
        exchange = get_exchange()

        # 2. Validate Inputs
        side = side.lower()
        validate_inputs(symbol, side, amount)
        
        if price <= 0:
            raise ValueError("Price must be greater than 0.")

        logger.info(f"Preparing LIMIT {side} order: {amount} {symbol} @ {price}")

        # 3. Execute Order
        # ccxt requires (symbol, side, amount, price) for limit orders
        order = exchange.create_limit_order(symbol, side, amount, price)

        # 4. Log Success
        # Note: Limit orders might not fill immediately. They sit in the order book.
        logger.info(f"SUCCESS: Limit Order placed. ID: {order['id']}, Status: {order['status']}")
        print(f"SUCCESS: Limit {side} order placed at {price}. ID: {order['id']}")
        
        return order

    except Exception as e:
        # 5. Error Handling
        logger.error(f"FAILED: {str(e)}")
        print(f"ERROR: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Binance Futures Limit Order")
    
    parser.add_argument("symbol", type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument("side", type=str, choices=["buy", "sell", "BUY", "SELL"], help="Order side")
    parser.add_argument("amount", type=float, help="Quantity to trade")
    parser.add_argument("price", type=float, help="Limit Price")

    args = parser.parse_args()

    place_limit_order(args.symbol, args.side, args.amount, args.price)