from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Replace 'YOUR_TOKEN_HERE' with the token you got from @BotFather
TOKEN = 'YOUR_TOKEN_HERE'

# /start command: Sends a welcome message
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "Hello! I am your assignment chatbot.\n"
        "Use /help to see what I can do."
    )
    await update.message.reply_text(welcome_text)

# /help command: Lists available commands
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "Available Commands:\n"
        "/start - Start the bot\n"
        "/help - Show this list\n"
        "/echo <message> - I will repeat your message"
    )
    await update.message.reply_text(help_text)

# /echo command: Echoes the user's message
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # context.args collects everything after the /echo command as a list
    user_message = " ".join(context.args)
    
    if user_message:
        await update.message.reply_text(user_message)
    else:
        await update.message.reply_text("Please provide a message. Example: /echo Hello!")

if __name__ == '__main__':
    # Initialize the application
    app = ApplicationBuilder().token(TOKEN).build()

    # Add handlers for the required commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("echo", echo))

    print("Bot is running...")
    app.run_polling()