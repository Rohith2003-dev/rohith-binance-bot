import argparse
import time
import sys
import os

# Fix imports to allow running this script directly from the root folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import setup_logger, get_exchange, validate_inputs

logger = setup_logger()

def execute_twap(symbol, side, total_amount, duration_minutes, interval_seconds):
    """
    Executes a TWAP strategy:
    Splits total_amount into smaller orders executed every interval_seconds 
    over duration_minutes.
    """
    try:
        exchange = get_exchange()
        side = side.lower()
        
        # 1. Calculate Strategy Parameters
        total_seconds = duration_minutes * 60
        num_orders = int(total_seconds // interval_seconds)
        
        if num_orders == 0:
            raise ValueError("Duration is too short for the given interval.")

        amount_per_order = total_amount / num_orders

        # 2. Validate basics
        validate_inputs(symbol, side, total_amount)

        logger.info("=" * 50)
        logger.info(f"STARTING TWAP STRATEGY: {symbol} {side}")
        logger.info(f"Total: {total_amount} | Duration: {duration_minutes}m | Interval: {interval_seconds}s")
        logger.info(f"Plan: {num_orders} orders of ~{amount_per_order:.4f} {symbol}")
        logger.info("=" * 50)

        # 3. Execution Loop
        for i in range(num_orders):
            logger.info(f"--- TWAP Slice {i+1}/{num_orders} ---")
            
            # Place the mini market order
            # (In a real bot, you might use limit orders here, but we use market for guaranteed filling)
            order = exchange.create_market_order(symbol, side, amount_per_order)
            
            logger.info(f"Slice Filled: {order['id']} @ {order['average']}")
            print(f"Executed slice {i+1}/{num_orders}: {amount_per_order:.4f} {symbol}")

            # Wait for next interval (unless it's the last order)
            if i < num_orders - 1:
                time.sleep(interval_seconds)

        logger.info("TWAP STRATEGY COMPLETED SUCCESSFULLY.")

    except KeyboardInterrupt:
        logger.warning("TWAP Strategy stopped manually by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"TWAP FAILED: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Execute TWAP Strategy")
    
    parser.add_argument("symbol", type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument("side", type=str, choices=["buy", "sell"], help="Order side")
    parser.add_argument("total_amount", type=float, help="Total quantity to trade")
    parser.add_argument("duration", type=float, help="Total duration in minutes")
    parser.add_argument("interval", type=int, help="Interval between orders in seconds")

    args = parser.parse_args()

    execute_twap(args.symbol, args.side, args.total_amount, args.duration, args.interval)