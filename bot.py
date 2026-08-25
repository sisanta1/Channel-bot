from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# ==========================================
# CONFIG
# ==========================================

BOT_TOKEN = "8713947560:AAGayEIEYl5cGOZtEgy3YcgP4GjKTyZpYnk"

CHANNEL = "@sisananta"

PERSONAL_URL = "https://t.me/S4nanta"
STORE_URL = "https://t.me/miroslav889"
TESTI_URL = "https://t.me/vithagoras"


# ==========================================
# TOMBOL
# ==========================================

def tombol():

    keyboard = [
        [
            InlineKeyboardButton(
                "CONTACT ↗",
                url=PERSONAL_URL
            ),
            InlineKeyboardButton(
                "STORE ↗",
                url=STORE_URL
            ),
            InlineKeyboardButton(
                "TESTI ↗",
                url=TESTI_URL
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


# ==========================================
# /START
# ==========================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🔥 BOT POSTER AKTIF\n\n"
        "Cara menggunakan:\n\n"
        "1. Kirim foto/video atau teks\n"
        "2. Reply pesan tersebut\n"
        "3. Ketik /post\n\n"
        "Bot akan mengirimnya ke channel."
    )


# ==========================================
# /POST
# ==========================================

async def post(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # Harus reply ke pesan
    if not update.message.reply_to_message:

        await update.message.reply_text(
            "❌ Reply pesan yang mau diposting dengan /post"
        )
        return

    pesan = update.message.reply_to_message

    try:

        await context.bot.copy_message(
            chat_id=CHANNEL,
            from_chat_id=pesan.chat_id,
            message_id=pesan.message_id,
            reply_markup=tombol()
        )

        await update.message.reply_text(
            "✅ Berhasil diposting ke channel!"
        )

    except Exception as e:

        await update.message.reply_text(
            f"❌ Gagal mengirim:\n\n{e}"
        )


# ==========================================
# MAIN
# ==========================================

def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CommandHandler("post", post)
    )

    print("================================")
    print("     BOT POSTER BERJALAN")
    print("================================")

    app.run_polling()


if __name__ == "__main__":
    main()