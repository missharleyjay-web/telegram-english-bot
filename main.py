from dotenv import load_dotenv
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import openai

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hi! I will help you practice English. Type in English and I'll correct your text with explanations."
    )

async def correct_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":f"Correct my English and explain mistakes clearly: {text}"}]
        )
        corrected = response['choices'][0]['message']['content']
        await update.message.reply_text(corrected)
    except Exception as e:
        await update.message.reply_text(f"⚠️ Error: {e}")

async def topic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":"Give me an interesting topic for chatting in English with 3 discussion questions."}]
        )
        topic_text = response['choices'][0]['message']['content']
        await update.message.reply_text(topic_text)
    except Exception as e:
        await update.message.reply_text(f"⚠️ Error: {e}")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("topic", topic))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, correct_text))
    app.run_polling()

if name == "main":
    main()