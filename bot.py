import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

from scraper import fetch_article
from summarizer import summarize
from vault import collect_existing_tags, write_note

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def is_url(text: str) -> bool:
    return text.strip().startswith("http://") or text.strip().startswith("https://")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if not is_url(text):
        await update.message.reply_text("請傳送文章網址（以 http:// 或 https:// 開頭）")
        return

    url = text

    # Non-critical acknowledgment — if Telegram is slow, still proceed
    try:
        await update.message.reply_text("收到連結，處理中...")
    except Exception:
        logger.warning("Could not send acknowledgment, continuing anyway")

    try:
        article = fetch_article(url)
        existing_tags = collect_existing_tags()
        result = summarize(article["title"], article["text"], existing_tags)
        filepath = write_note(result["title"], url, result["summary"], result["tags"])

        await update.message.reply_text(
            f"✅ 已儲存到 Obsidian\n\n"
            f"📄 {result['title']}\n"
            f"🏷 {' '.join(f'#{t}' for t in result['tags'])}\n"
            f"📁 {filepath.name}"
        )

    except Exception as e:
        logger.error(f"Error processing {url}: {e}")
        try:
            await update.message.reply_text(f"處理失敗：{e}")
        except Exception:
            logger.error("Failed to send error message to Telegram")


def build_app(token: str):
    app = ApplicationBuilder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    return app
