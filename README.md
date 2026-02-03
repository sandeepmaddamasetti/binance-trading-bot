# Binance Futures Trading Bot (USDT-M)

A professional-grade Python command-line tool designed to interface with the Binance Futures Testnet. This project demonstrates modular software design, rigorous input validation, and comprehensive logging for financial applications.

## 🚀 Overview
This bot allows users to place **Market** and **Limit** orders on the Binance Futures Testnet without risking real capital. It is built with a focus on:
- **Decoupling:** Separation of CLI, validation, and API logic.
- **Reliability:** Graceful handling of network errors and API exceptions.
- **Traceability:** Detailed logging of every request and response in `trading.log`.

## 🛠 Tech Stack
- **Language:** Python 3.8+
- **Libraries:** `python-binance` (API), `python-dotenv` (Security), `argparse` (CLI)

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-link>
cd trading_bot

2. Set Up Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Configuration (.env)
Create a .env file in the root directory and add your Binance Testnet keys:
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret

💻 Usage
Run the bot using the following command structure:

Place a Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

Place a Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 60000

Help Menu
To see all available options:
python cli.py --help

📂 Project Structure
trading_bot/
├── bot/
│   ├── __init__.py       # Package marker
│   ├── client.py         # Binance connection logic
│   ├── validators.py     # Input sanitization (The Guard)
│   └── logging_config.py # Logging setup
├── cli.py                # Main Entry Point
├── .env                  # Private API Keys (Hidden)
├── .gitignore            # Security rules
├── requirements.txt      # Project dependencies
└── trading.log           # Trade history and errors

 🛡 Validation & Error Handling
The bot performs several checks before communicating with Binance:

Side Validation: Ensures only BUY or SELL is accepted.

Type Validation: Validates MARKET vs LIMIT logic.

Requirement Check: Automatically fails if a price is missing for a LIMIT order.

API Errors: Catches common exchange errors like "Insufficient Margin" or "Invalid Symbol" without crashing.


📝 Author
Sandeep Maddamasetti

Transitioning from Construction Professional to Software Engineer

