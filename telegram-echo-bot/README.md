# Telegram Echo Bot

A simple Telegram bot built using Python and the `python-telegram-bot` library.

## Features

- `/start` - Displays a welcome message.
- `/help` - Shows the list of available commands.
- `/echo <message>` - Repeats the message sent by the user.

## Project Structure

```
telegram-echo-bot/
│── bot.py
│── requirements.txt
│── .env
│── .gitignore
│── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/telegram-echo-bot.git
```

2. Go to the project folder:

```bash
cd telegram-echo-bot
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Telegram Bot Token:

```text
BOT_TOKEN=YOUR_BOT_TOKEN
```

5. Run the bot:

```bash
python bot.py
```

## Requirements

- Python 3.13 (recommended)
- python-telegram-bot==20