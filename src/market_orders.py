import argparse
import sys
from utils import setup_logger, get_exchange, validate_inputs

# Initialize Logger
logger = setup_logger()

def place_market_order(symbol, side, amount):
    """
    Executes a market order on Binance Futures.
    """
    try:
        # 1. Setup Connection
        exchange = get_exchange()

        # 2. Validate Inputs
        # Ensure side is lowercase for the API
        side = side.lower()
        validate_inputs(symbol, side, amount)

        logger.info(f"Preparing MARKET {side} order: {amount} {symbol}")

        # 3. Execute Order
        # ccxt handles the specific API endpoint for futures automatically
        order = exchange.create_market_order(symbol, side, amount)

        # 4. Log Success
        # 'id' is the unique order ID from Binance
        # 'average' is the average fill price
        logger.info(f"SUCCESS: Order {order['id']} filled. Avg Price: {order['average']}")
        print(f"SUCCESS: Market {side} order placed. ID: {order['id']}")
        
        return order

    except Exception as e:
        # 5. Error Handling
        # Logs the full error trace to bot.log for debugging
        logger.error(f"FAILED: {str(e)}")
        print(f"ERROR: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    # CLI Argument Parsing
    parser = argparse.ArgumentParser(description="Place a Binance Futures Market Order")
    
    parser.add_argument("symbol", type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument("side", type=str, choices=["buy", "sell", "BUY", "SELL"], help="Order side")
    parser.add_argument("amount", type=float, help="Quantity to trade")

    args = parser.parse_args()

    # Run the function
    place_market_order(args.symbol, args.side, args.amount)