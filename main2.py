from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters
TOKEN = '8607278774:AAGVT6B9hVySdmsuvzhHvRnIxU7Nb16TIN4'
DESTS = [7400395514, 5414062577]
LINK0 = "https://t.me/tawseeljeedah"
async def forward(update: Update, context):
    text = update.message.text or ""
    new_text = text
    print("WASAL:", text, flush=True)
    if not text:
        return
    # لازم تكون طلب مشوار / سائق
    if not any(k in text for k in ["سائق", "سواق", "مشوار", "توصيل", "ابغى", "مطلوب"]):
        print("تجاهل: مو طلب سائق", flush=True)
        return
    # لازم تكون في جدة او مكة او شهري
    if not any(k in text for k in ["جدة", "جده", "مكة", "مكه", "شهري"]):
        print("تجاهل: مو جدة ولا مكة ولا شهري", flush=True)
        return
    new_text = text + "\n\nLINK: " + LINK0
    gid = str(update.message.chat.id).replace("-100", "")
    link = f"https://t.me/c/{gid}/{update.message.message_id}"
    buttons = [[InlineKeyboardButton("قبول", url=link)], [InlineKeyboardButton("رفض", url=link)]]
    for _d in DESTS:
        await context.bot.send_message(chat_id=_d, text=new_text, reply_markup=InlineKeyboardMarkup(buttons))
    print("TAM", flush=True)
app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, forward))
print("SHAGHAL...", flush=True)
app.run_polling()
