# CodeAlpha_StockPortfolioTracker

A console-based Stock Portfolio Tracker built in Python as part of the **CodeAlpha Python Programming Internship** (Task 2).

## Overview
This script allows users to build a mock stock portfolio by entering stock ticker symbols and quantities. It calculates the value of each holding and the total investment using a predefined dictionary of stock prices, with an option to save the summary to a `.txt` file.

## Features
- Hardcoded stock price dictionary (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`)
- Interactive console input for stock symbols and quantities
- Input validation for unknown tickers and non-positive/non-numeric quantities
- Calculates per-stock and total investment value
- Optional export of the portfolio summary to `portfolio_summary.txt`

## Key Concepts Used
- Python Dictionaries
- `while` loops and conditional statements
- Error handling (`try-except`)
- Basic arithmetic
- File handling (`.txt` export)

## How to Run
1. Ensure **Python 3** is installed.
2. Clone the repository:
   ```bash
   git clone https://github.com/Juhili3103/CodeAlpha_StockPortfolioTracker.git
cd CodeAlpha_StockPortfolioTracker
