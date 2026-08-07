# 💰 Income & Expense Telegram Bot

A Telegram bot for tracking personal income and expenses.

The bot allows users to record financial transactions, organize them, view transaction history, and analyze their spending through statistics.

## ✨ Features

* 💰 Add income
* 💸 Add expenses
* 📊 View financial statistics
* 📋 Track transaction history
* 🗂️ Organize financial records
* 🔄 Multi-step interaction flow using FSM
* ⌨️ Custom Telegram keyboards
* 🗄️ Database integration
* 🧩 Modular project structure

## 🛠️ Technologies

* Python
* Aiogram 3.x
* SQL / Database
* FSM (Finite State Machine)
* python-dotenv
* Telegram Bot API

## 📁 Project Structure

```text
Kirim-Chiqim-Bot/
├── buttons.py
├── clear_history.py
├── commands.py
├── config.py
├── db.py
├── flow.py
├── run.py
├── state.py
├── statistics.py
├── requirements.txt
└── .gitignore
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/abduqodirabdujabborov433-stack/Kirim-Chiqim-Bot.git
cd Kirim-Chiqim-Bot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file and add your Telegram bot token:

```env
BOT_TOKEN=your_bot_token
```

### 5. Run the bot

```bash
python run.py
```

## 🎯 Purpose

This project was created to practice building Telegram bots with Python and Aiogram, working with databases, FSM, custom keyboards, and modular project architecture.

## 📌 Future Improvements

Possible future improvements include:

* PostgreSQL support
* User authentication
* More detailed financial analytics
* Export transactions to CSV/Excel
* Monthly reports
* Django-based web administration
* Docker deployment

## 👨‍💻 Author

**Abduqodir Abdujabborov**

Python Backend Developer
