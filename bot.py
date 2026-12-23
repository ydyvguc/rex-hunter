import os
import random
import string
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
ALPHABET = string.ascii_lowercase + string.digits

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في REX HUNTER.\n"
        "يولّد هذا البوت اقتراحات يوزرات قصيرة.\n"
        "لا يؤكد التوفر؛ تحقق من الاسم داخل TikTok.\n\n"
        "استخدم /generate أو /generate 30"
    )

async def generate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    count = 20
    if context.args:
        try:
            count = max(1, min(int(context.args[0]), 50))
        except ValueError:
            await update.message.reply_text("مثال: /generate 20")
            return
    patterns = [
        lambda: "".join(random.choices(ALPHABET, k=4)),
        lambda: random.choice(string.ascii_lowercase) + random.choice(ALPHABET)
                  + "_" + random.choice(ALPHABET),
        lambda: random.choice(ALPHABET) + "."
                  + "".join(random.choices(ALPHABET, k=2)),
    ]
    names = []
    while len(names) < count:
        name = random.choice(patterns)()
        if name not in names:
            names.append(name)
    await update.message.reply_text(
        "اقتراحات أسماء — التوفر غير مؤكد:\n" +
        "\n".join(names)
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("generate", generate))
    app.run_polling()

if __name__ == "__main__":
    main()
