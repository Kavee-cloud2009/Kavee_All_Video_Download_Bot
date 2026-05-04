import yt_dlp
import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.request import HTTPXRequest

# BotFather ගෙන් ලැබුණු Token එක මෙතනට දාන්න
TOKEN = '8727590424:AAG3rAZ00g1MZ4gYH8QglWweVKMYpPVMixo'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ආයුබෝවන්! වීඩියෝ ලින්ක් එකක් එවන්න. මම එය ඩවුන්ලෝඩ් කර එවන්නම්.")

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    chat_id = update.message.chat_id
    await update.message.reply_text("වීඩියෝ එක සකසමින් පවතී... කරුණාකර රැඳී සිටින්න.")

    try:
        ydl_opts = {
            'format': 'best[height<=480]', 
            'outtmpl': 'video_%(id)s.mp4',
            'noplaylist': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as video:
            await context.bot.send_video(chat_id=chat_id, video=video, write_timeout=1000)
        
        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"වැරැද්දක් සිදුවුණා: {e}")

def main():
    # මෙහිදී සම්බන්ධතාවය විසන්ධි නොවීමට වැඩි කාලයක් ලබා දී ඇත
    request_config = HTTPXRequest(connect_timeout=1000, read_timeout=1000)
    app = Application.builder().token(TOKEN).request(request_config).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))
    
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
