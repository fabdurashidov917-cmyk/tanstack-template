import os
import logging
import requests
from telegram import Update, InputMediaPhoto
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
from keep_alive import keep_alive

# .env yuklash
load_dotenv()

# Tokenlar
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

# Log
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Pexels API sozlamalari
PEXELS_SEARCH_URL = "https://api.pexels.com/v1/search"
HEADERS = {"Authorization": PEXELS_API_KEY}

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Salom! Men sizga Pexels’dagi eng sifatli rasmlarni topib beraman.\n\n"
        "🔍 Menga oddiy so‘rov yuboring, masalan:\n"
        "- *sunset over the mountains*\n"
        "- *luxury black car at night*\n"
        "- *beautiful girl portrait*\n"
        "- *modern office interior*\n\n"
        "Men sizga 10 ta eng mos rasmni yuboraman 📸"
    )
    await update.message.reply_text(text, parse_mode="Markdown")

# Pexels API bilan qidiruv
def search_pexels(query: str, per_page: int = 10):
    params = {
        "query": query,
        "per_page": per_page,
        "orientation": "landscape",
        "size": "large"
    }
    resp = requests.get(PEXELS_SEARCH_URL, headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()

# Asosiy handler
async def handle_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    msg = await update.message.reply_text(f"🔎 Qidirilmoqda: *{query}* ...", parse_mode="Markdown")

    try:
        data = search_pexels(query)
        photos = data.get("photos", [])

        if not photos:
            await msg.edit_text("😢 Hech qanday natija topilmadi. Boshqa so‘zni sinab ko‘ring.")
            return

        media_group = []
        for photo in photos[:10]:
            url = photo["src"]["large2x"]
            photographer = photo.get("photographer", "Unknown")
            purl = photo.get("url", "")
            caption = f"📸 {photographer}\n🔗 [View on Pexels]({purl})"
            media_group.append(InputMediaPhoto(media=url, caption=caption, parse_mode="Markdown"))

        await update.message.reply_media_group(media_group)
        await msg.delete()

    except Exception as e:
        logger.exception(e)
        await msg.edit_text("❌ Qidiruvda xatolik yuz berdi. Keyinroq urinib ko‘ring.")


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_search))

    # Flask orqali doimiy online
    keep_alive()
    app.run_polling()


if __name__ == "__main__":
    main()

