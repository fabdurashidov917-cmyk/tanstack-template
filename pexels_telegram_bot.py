import os
import logging
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

# .env faylni yuklash (faqat lokal ishga tushirish uchun)
load_dotenv()

TELEGRAM_TOKEN = os.getenv("8087672377:AAGI2oMrp16P3iMflc0e1rUkETZNc-uFwf0")
PEXELS_API_KEY = os.getenv("98nHHFtqwYvfDtEEpZigYPyWCl9Y9FLqUKBKWNpM3zLLwHSrF84VfLeN")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

PEXELS_SEARCH_URL = "https://api.pexels.com/v1/search"
HEADERS = {"Authorization": "98nHHFtqwYvfDtEEpZigYPyWCl9Y9FLqUKBKWNpM3zLLwHSrF84VfLeN"}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! Menga so‘rov yuboring (masalan: 'mountain' yoki 'cat').")

def search_pexels(query: str, per_page: int = 3):
    params = {"query": query, "per_page": per_page}
    resp = requests.get(PEXELS_SEARCH_URL, headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()

async def handle_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.message.text.strip()
    msg = await update.message.reply_text(f"🔍 Qidirilmoqda: {q}")
    try:
        data = search_pexels(q)
        photos = data.get("photos", [])
        if not photos:
            await msg.edit_text("Hech narsa topilmadi 😢")
            return

        photo = photos[0]
        url = photo["src"]["original"]
        photographer = photo.get("photographer", "Unknown")
        link = photo.get("url", "")
        caption = f"📸 {photographer}\n🔗 {link}"

        await update.message.reply_photo(photo=url, caption=caption)
        await msg.delete()
    except Exception as e:
        logger.exception(e)
        await msg.edit_text("Xatolik yuz berdi.")

def main():
    app = ApplicationBuilder().token("8087672377:AAGI2oMrp16P3iMflc0e1rUkETZNc-uFwf0").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_search))
    app.run_polling()

if __name__ == "__main__":
    main()
# Faylning eng pastiga qo'y
from keep_alive import keep_alive
keep_alive()
