 import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CallbackQueryHandler, CommandHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

def get_buttons():
    keyboard = [
        [InlineKeyboardButton("📚 بايثون", callback_data="python")],
        [InlineKeyboardButton("🤖 منو انت؟", callback_data="who")],
        [InlineKeyboardButton("😂 نكتة", callback_data="joke")],
        [InlineKeyboardButton("👋 سلام", callback_data="hello")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا بيك انا كانتو ❤️\nاختار من القائمة:", reply_markup=get_buttons())

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "python":
        text = "بايثون لغة سهلة وقوية.\nاول درس: print('انا كانتو')"
    elif query.data == "who":
        text = "انا كانتو، بوت عملو عثمان عشان يعلمك البرمجة"
    elif query.data == "joke":
        text = "ليه الكمبيوتر زعلان؟\nعشان واحد ضغط عليهو Ctrl + Alt + Delete 😂"
    else:
        text = "هلا بيك! داير تتعلم شنو الليلة؟"
    await query.edit_message_text(text=text, reply_markup=get_buttons())

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اختار من القائمة:", reply_markup=get_buttons())

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
