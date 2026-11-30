import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN", "8876628271:AAFpZzgOf7ysIQYAHxoGe4UgNhMgm7nrJic")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(">> ចុចទីនេះដើម្បីមើលរបៀបទិញ", callback_data="how_to_buy")],
        [InlineKeyboardButton("សេវាកម្ម Facebook / TikTok", callback_data="smm_social")],
        [InlineKeyboardButton("បង់ប្រាក់ KHQR / ACLEDA", callback_data="payment_info")],
        [InlineKeyboardButton("ទាក់ទង Admin", callback_data="contact_admin")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "<b>សូមស្វាគមន៍មកកាន់ Bot!</b>\nសូមចុចជ្រើសរើសប៊ូតុងខាងក្រោម៖",
        parse_mode="HTML",
        reply_markup=reply_markup,
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    replies = {
        "how_to_buy": (
            "<b>របៀបទិញ៖</b>\n"
            "1. ជ្រើសរើសសេវាកម្មដែលអ្នកចង់បាន\n"
            "2. ផ្ទេរប្រាក់តាម KHQR ឬ ACLEDA\n"
            "3. ផ្ញើវិក្កយបត្រ ឬ Link មកកាន់ Admin"
        ),
        "smm_social": (
            "<b>សេវាកម្ម Facebook / TikTok៖</b>\n"
            "- 1,000 Views / Likes តម្លៃចាប់ផ្តើមពី $0.07 - $0.10\n"
            "ផ្ញើ Link ដែលអ្នកចង់បង្កើនមកកាន់ Admin ដើម្បីរៀបចំ។"
        ),
        "payment_info": (
            "<b>ការបង់ប្រាក់៖</b>\n"
            "- ទទួល KHQR បាគង និង ACLEDA\n"
            "សូមបញ្ជាក់ចំនួនទឹកប្រាក់ជាមួយ Admin មុនផ្ទេរ។"
        ),
        "contact_admin": "<b>ទាក់ទង Admin៖</b> សូមផ្ញើសារ ឬ username support របស់អ្នកនៅទីនេះ។",
    }

    text = replies.get(query.data, "បានជ្រើសរើស៖ " + query.data)
    await query.message.reply_text(text, parse_mode="HTML")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot is running...")
    app.run_polling()
