from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "8573409524:AAFNLz0TGOEFeCvrjdl6bJ9oIrtmQ-GtBho"
CHANNEL_USERNAME = "@firstsurveyplus"
APP_LINK = "https://firstsurveyplus.base44.app"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 Join Channel", url="https://t.me/firstsurveyplus")],
        [InlineKeyboardButton("✅ I Joined", callback_data="check_join")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Welcome to First Survey Plus!\n\n"
        "Please join our Telegram Channel first.\n"
        "After joining, click the 'I Joined' button below.",
        reply_markup=reply_markup
    )


async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)

    if member.status in ["member", "administrator", "creator"]:
        keyboard = [
            [InlineKeyboardButton("🚀 Open First Survey Plus", url=APP_LINK)]
        ]

        await query.edit_message_text(
            "✅ Verification Successful!\n\n"
            "You have joined the channel.\n"
            "Click the button below to open the app.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await query.answer(
            "Please join our Telegram Channel first.",
            show_alert=True
        )


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check_join))

print("Bot is running...")

app.run_polling()