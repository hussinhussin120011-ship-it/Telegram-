from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

TOKEN=os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb=[
        [InlineKeyboardButton("📖 أسئلة الأدب",callback_data="adab")],
        [InlineKeyboardButton("📝 الأسئلة الوزارية",callback_data="wazary")],
        [InlineKeyboardButton("📚 الملازم",callback_data="malazim")],
        [InlineKeyboardButton("📄 المرشحات",callback_data="murashahat")]
    ]
    await update.message.reply_text("📚 أهلاً بك\n\nاختر القسم:",reply_markup=InlineKeyboardMarkup(kb))

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q=update.callback_query
    await q.answer()
    await q.message.reply_text("🚧 سيتم إضافة الملفات قريبًا.")

app=Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CallbackQueryHandler(buttons))
app.run_polling()
