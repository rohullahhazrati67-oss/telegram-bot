from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "توکن_ربات_اینجا"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام 👋\n"
        "به ربات آموزشی خوش آمدی.\n\n"
        "📚 آموزش‌ها در ۳ گام:\n"
        "1️⃣ گام اول: 3 آموزش\n"
        "2️⃣ گام دوم: 7 آموزش\n"
        "3️⃣ گام سوم: 5 آموزش"
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
