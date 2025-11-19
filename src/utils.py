import logging
import os
import sys
import ccxt
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def setup_logger():
    """
    Configures the logger to write to 'bot.log' and the console.
    Requirement: Structured 'bot.log' with timestamps.
    """
    logger = logging.getLogger("BinanceBot")
    logger.setLevel(logging.INFO)

    # Create handlers if they don't exist (prevents duplicate logs)
    if not logger.handlers:
        # File Handler - Writes to bot.log
        file_handler = logging.FileHandler("bot.log")
        file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

        # Stream Handler - Writes to Console
        console_handler = logging.StreamHandler(sys.stdout)
        console_formatter = logging.Formatter('%(levelname)s: %(message)s')
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

    return logger

def get_exchange():
    """
    Initializes the Binance Futures connection.
    Requirement: Binance USDT-M Futures[cite: 3].
    """
    api_key = os.getenv("BINANCE_API_KEY")
    secret = os.getenv("BINANCE_SECRET")

    if not api_key or not secret:
        raise ValueError("API credentials not found in .env file.")

    exchange = ccxt.binance({
        'apiKey': api_key,
        'secret': secret,
        'enableRateLimit': True,
        'options': {
            'defaultType': 'future'  # CRITICAL: Switches to Futures mode
        }
    })
    return exchange

def validate_inputs(symbol, side, quantity):
    """
    Validates inputs before sending to API.
    Requirement: Validate inputs (symbol, quantity)[cite: 14].
    """
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    
    valid_sides = ['buy', 'sell']
    if side.lower() not in valid_sides:
        raise ValueError(f"Side must be 'buy' or 'sell'. Received: {side}")
    
    if not symbol.endswith("USDT"):
        raise ValueError(f"Invalid symbol '{symbol}'. Expected format like 'BTCUSDT'.")