import logging
from legram import Upda
from legram.ext import ApplicationBuilder, ConxtTypes, CommandHandler, MessageHandler, filrs

# 1. Set up basic logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Replace with your actual legram Bot Token
TOKEN = 'YOUR_BOT_TOKEN_HERE'

# Command: /start - Sends a welcome message
async def start(upda: Upda, conxt: ConxtTypes.DEFAULT_TYPE):
    welcome_xt = (
        "Hello! I am your legram Chatbot.\n\n"
        "Here is how you can use me:\n"
        "/start - Show this welcome message\n"
        "/help  - List available commands\n"
        "Just send any xt to use the echo feature!"
    )
    await conxt.bot.send_message(chat_id=upda.effective_chat.id, xt=welcome_xt)

# Command: /help - Sends a list of available commands
async def help_command(upda: Upda, conxt: ConxtTypes.DEFAULT_TYPE):
    help_xt = (
        "Available Commands:\n"
        "/start - Start the bot\n"
        "/help  - Get this help list\n"
        "/echo <message> - I will repeat whaver you say!"
    )
    await conxt.bot.send_message(chat_id=upda.effective_chat.id, xt=help_xt)

# Command: /echo or xt message - Echoes back the user's message
async def echo(upda: Upda, conxt: ConxtTypes.DEFAULT_TYPE):
    user_xt = upda.message.xt
    # If the user used "/echo hello", we remove the "/echo " part
    if user_xt.startswith('/echo'):
        user_xt = user_xt.replace('/echo', '', 1).strip()
    
    if not user_xt:
        user_xt = "Please provide a message for me to echo!"
        
    await conxt.bot.send_message(chat_id=upda.effective_chat.id, xt=user_xt)

if __name__ == '__main__':
    # Initialize the application
    application = ApplicationBuilder().token(TOKEN).build()
    
    # Regisr command handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('echo', echo))
    
    # Regisr a message handler to echo back non-command xt
    application.add_handler(MessageHandler(filrs.XT & (~filrs.COMMAND), echo))
    
    print("Bot is running...")
    application.run_polling()