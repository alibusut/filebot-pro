import os
import logging
import aiohttp
from pyrogram import Client, filters
from pyrogram.types import Message
import asyncio

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Config from Environment Variables
API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

# Initialize Bot
app = Client("nekoo_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

async def progress(current, total, status_msg, action):
    """Update progress every 5 seconds"""
    try:
        percentage = current * 100 / total
        if current % (5 * 1024 * 1024) == 0: # Update every 5MB roughly
             await status_msg.edit(f"{action}: {percentage:.1f}%")
    except Exception:
        pass

@app.on_message(filters.private & (filters.document | filters.video | filters.audio | filters.voice | filters.photo))
async def handle_file(client: Client, message: Message):
    # Send status message
    status_msg = await message.reply_text("⏳ جاري المعالجة...")
    
    try:
        # Get file attributes
        media = getattr(message, message.media.value)
        file_name = getattr(media, "file_name", "file")
        if not file_name:
            if message.photo: file_name = "photo.jpg"
            elif message.voice: file_name = "voice.ogg"
            elif message.video: file_name = "video.mp4"
            elif message.audio: file_name = "audio.mp3"

        file_size = getattr(media, "file_size", 0)

        # 1. Download stream generator
        async def file_generator():
            async for chunk in client.stream_media(message, limit=0):
                yield chunk

        # 2. Upload to Nekoo using aiohttp with stream
        # Note: We need to construct multipart manually or use a library that supports async generators in multipart
        # aiohttp supports passing a generator as data, but for multipart it's trickier.
        # Let's use a simpler approach: Download to disk if < 500MB, otherwise stream if possible.
        # But for "Excellence", true streaming is best.
        
        # Simple approach for now to ensure reliability on free tier (disk space might be low):
        # We will use Pyrogram's download to disk, then upload.
        # Render free tier has ephemeral disk, enough for reasonable files.
        # If user wants 2GB, we really should stream.
        
        # Let's try direct streaming pipe
        form = aiohttp.FormData()
        form.add_field('file', file_generator(), filename=file_name)
        
        async with aiohttp.ClientSession() as session:
            await status_msg.edit("🚀 جاري الرفع إلى Nekoo.ru...")
            async with session.post("https://nekoo.ru/api/upload", data=form) as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get("status") == "success":
                        url = data.get("url")
                        await status_msg.edit(
                            f"✅ **تم الرفع!**\n\n"
                            f"📄 **الملف:** `{file_name}`\n"
                            f"📦 **الحجم:** `{file_size / 1024 / 1024:.2f} MB`\n\n"
                            f"🔗 **الرابط:** {url}",
                            disable_web_page_preview=True
                        )
                    else:
                        await status_msg.edit(f"❌ خطأ من Nekoo: {data}")
                else:
                    text = await response.text()
                    await status_msg.edit(f"❌ فشل الرفع: {response.status} - {text}")

    except Exception as e:
        logger.error(f"Error: {e}")
        await status_msg.edit(f"❌ حدث خطأ: {str(e)}")

print("Bot Started!")
app.run()
