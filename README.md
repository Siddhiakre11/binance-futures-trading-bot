# 🚀 Binance Futures Testnet Trading Bot

A Python-based Command Line Interface (CLI) application that interacts with the Binance Futures Testnet API to place MARKET and LIMIT orders. The project demonstrates API integration, input validation, logging, and error handling using clean and modular Python code.

---

## 📌 Features

* ✅ Place MARKET Orders
* ✅ Place LIMIT Orders
* ✅ Command Line Interface (CLI)
* ✅ Input Validation
* ✅ Error Handling
* ✅ Logging of Requests & Responses
* ✅ Secure API Key Management using `.env`
* ✅ Binance Futures Testnet Integration

---

## 📁 Project Structure

```text
Trading Bot/
│
├── Bot/
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   ├── validators.py
│   └── __init__.py
│
├── logs/
├── .env
├── .gitignore
├── README.md
├── cli.py
├── requirements.txt
└── test_connection.py
```

---

## 🛠 Technologies Used

* Python 3
* python-binance
* python-dotenv
* argparse
* logging
* Binance Futures Testnet API

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/binance-futures-trading-bot.git
```

### 2. Navigate to the project

```bash
cd binance-futures-trading-bot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a `.env` file

```env
API_KEY=your_api_key
SECRET_KEY=your_secret_key
```

---

## ▶️ Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 10000
```

---

## 💻 Sample Output

```text
========== ORDER REQUEST ==========
Symbol         : BTCUSDT
Side           : BUY
Type           : MARKET
Quantity       : 0.001
===================================

========== ORDER RESPONSE ==========
✅ Order Placed Successfully

Order ID        : 21711161755
Status          : NEW
Executed Qty    : 0.0000
Average Price   : N/A
====================================
```

---

## 🔒 Logging

All requests, responses, and errors are stored in:

```text
logs/trading_bot.log
```

---

## 📚 Learning Outcomes

This project helped me understand:

* Python project structure
* REST API integration
* Environment variable management
* Command-line applications
* Input validation
* Logging and debugging
* Exception handling
* Git and GitHub workflow

---

## 👩‍💻 Author

**Siddhi Akre**

B.Tech Computer Engineering

Python Developer | AI & Backend Enthusiast
