"8370419715:AAEZeCEIX5GBj-zXVv2Z9CP56wp7ADmgIo4"
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔹 Replace this with your real token from BotFather
TOKEN = "8370419715:AAEZeCEIX5GBj-zXVv2Z9CP56wp7ADmgIo4"

# 🔹 /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey there! I'm Edutech Helper Bot 🤖\nType HELLO to talk to me!")

# 🔹 Respond to normal messages
async def reply_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower()

    if "hello" in user_text:
        await update.message.reply_text("HOW ARE U DOING?")
    elif "fine" in user_text or "good" in user_text:
        await update.message.reply_text("Glad to hear that 😊")
    elif "who are you" in user_text:
        await update.message.reply_text("I'm your Edutech Helper Bot 🤖 created by Jayjay!")
    else:
        await update.message.reply_text("I didn’t understand that 😅. Try saying HELLO!")

# 🔹 Run bot
if __name__ == "__main__":
    print("✅ Edutech Helper Bot is running...")
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_text))

    app.run_polling()