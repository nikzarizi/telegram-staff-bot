
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

import requests

from telegram import InputFile

import os

TOKEN = os.environ.get("7399418060:AAEHkkfeD16AaMrqK220RxeM8bm6enETdaY")

print("TOKEN:", TOKEN)

SCRIPT_URL = os.environ.get("https://script.google.com/macros/s/AKfycbyX7QI5bwjyrMf97RJx1d0hkmIovWF1JZpL15UFuA5fnCDHXHpS-4Q6olCbbciIEbVe/exec")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Welcome to Staff Search Bot\n\n"
        "Send Staff Name / Staff ID / Cost Centre"
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyword = update.message.text

    try:

        response = requests.get(
            SCRIPT_URL,
            params={"search": keyword}
        )

        data = response.json()

        if not data:

            await update.message.reply_text(
                "No record found."
            )

            return

        text = ""

        for item in data:

            text += (
                f"Number: {item['number']}\n"
                f"Name: {item['staffName']}\n"
                f"Staff ID: {item['staffID']}\n"
                f"Cost Centre: {item['costCentre']}\n"
                f"Org Unit: {item['orgUnit']}\n"
                f"------------------\n"
            )

        await update.message.reply_text(text)

    except Exception as e:

        await update.message.reply_text(str(e))

async def org(update: Update, context: ContextTypes.DEFAULT_TYPE):

    photo_path = "/storage/emulated/0/Pictures/ORG/org.jpg"

    with open(photo_path, "rb") as photo:

        await update.message.reply_photo(
            photo=photo,
            caption="ORGANIZATION CHART"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(CommandHandler("org", org))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        search
    )
)

print("BOT RUNNING...")

app.run_polling(drop_pending_updates=True)




