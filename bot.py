from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8818648564:AAF2OlVGPrQCBJnly6kzDUVo7cmIP1ydwbQ"

buttons = [
    ["خرید اشتراک"],
    ["پشتیبانی"]
]

reply_markup = ReplyKeyboardMarkup(buttons, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "به ربات Peaky VPN خوش اومدی",
        reply_markup=reply_markup
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot Started...")
app.run_polling()
