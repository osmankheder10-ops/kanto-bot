import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

def get_reply(text):
    text = text.lower()
    if "سلام" in text or "هلا" in text or "اهلين" in text:
        return "هلا بيك! انا كانتو، بوت بيعلمك البرمجة بالعربي السوداني 😎 اكتب بايثون عشان نبدأ"
    if "بايثون" in text or "python" in text:
        return "بايثون لغة سهلة وقوية. اول درس: print('انا كانتو')"
    if "منو انت" in text or "انت منو" in text:
        return "انا كانتو، بوت عملو عثمان عشان يعلمك البرمجة"
    if "شكرا" in text or "تسلم" in text:
        return "العفو يا بطل! واصل 👏"
    return "ما فهمت قصدك، جرب تكتب: سلام، بايثون، منو انت"

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(get_reply(update.message.text))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
