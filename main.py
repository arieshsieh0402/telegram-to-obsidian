import os
from dotenv import load_dotenv
from bot import build_app

load_dotenv()

if __name__ == "__main__":
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN not set in .env")

    app = build_app(token)
    print("Bot is running...")
    app.run_polling()
