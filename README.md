\# Rohith's Binance Futures Trading Bot



\## Overview

This project is a CLI-based trading bot for Binance USDT-M Futures. It supports core order types (Market, Limit) and advanced strategies (TWAP). It features robust logging and input validation.



\## Features

\* \*\*Core Orders:\*\* Place Market and Limit orders via command line.

\* \*\*Advanced Strategy:\*\* Time-Weighted Average Price (TWAP) execution.

\* \*\*Logging:\*\* All actions are recorded in `bot.log` with timestamps.

\* \*\*Security:\*\* API keys are loaded from environment variables.



\## Setup \& Installation



1\.  \*\*Prerequisites:\*\*

&nbsp;   \* Python 3.8+

&nbsp;   \* Binance Futures Testnet Account



2\.  \*\*Install Dependencies:\*\*

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



3\.  \*\*Configuration:\*\*

&nbsp;   \* Create a `.env` file in the root directory.

&nbsp;   \* Add your API credentials:

&nbsp;       ```env

&nbsp;       BINANCE\_API\_KEY=your\_api\_key\_here

&nbsp;       BINANCE\_SECRET=your\_secret\_key\_here

&nbsp;       ```



\## Usage

1\. Market Orders

Execute a trade immediately at the best available price.

\# python src/market\_orders.py BTCUSDT BUY 0.001

2\. Limit Orders

Place an order at a specific price.

\# Syntax: python src/limit\_orders.py \[SYMBOL] \[SIDE] \[AMOUNT] \[PRICE]

python src/limit\_orders.py BTCUSDT BUY 0.001 25000

3\. TWAP Strategy (Bonus)

Split a large order into smaller chunks over time.

\# Syntax: python src/advanced/twap.py \[SYMBOL] \[SIDE] \[TOTAL\_AMT] \[MINUTES] \[INTERVAL\_SEC]

python src/advanced/twap.py BTCUSDT BUY 0.01 5 60

