import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from openai import OpenAI

# ===== Config =====
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")   # BotFather Token
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")   # OpenAI API Key

if not TELEGRAM_TOKEN or not OPENAI_API_KEY:
    raise RuntimeError("Environment variables TELEGRAM_TOKEN and OPENAI_API_KEY are required")

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OpenAI Client
client = OpenAI(api_key=OPENAI_API_KEY)

# ===== Function to Reply =====
async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",  
            messages=[
                {"role": "system", "content": "မင်းဟာ မြန်မာလိုနဲ့ ပေါ့ပေါ့ပါးပါး လူတွေကဲ့သို့ အဆင်ပြေပြေ ဖြေမည့် စကားပြောသူပါ။ AI စကားမထည့်ပါနဲ့။"},
                {"role": "user", "content": user_message}
            ],
            max_tokens=300
        )

        reply_text = response.choices[0].message.content.strip()

        # Reply back to group
        await update.message.reply_text(reply_text)

    except Exception as e:
        logger.error(f"Error: {e}")
        await update.message.reply_text("😔 တစ်ခုခုမှားနေတယ်၊ နောက်မှ ထပ်စမ်းပါ")

# ===== Main Function =====
def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))
    app.run_polling()

if __name__ == "__main__":
    main()