import os
import re
from telethon import TelegramClient, events

# গিটহাব এনভায়রনমেন্ট থেকে তথ্য নিবে
API_ID = 34994881
API_HASH = '285043fb48651849e0f51e8233da962a'
# সেশন স্ট্রিং (এটি আমরা ধাপ ২-এ তৈরি করব)
STRING_SESSION = os.getenv("STRING_SESSION")

# চ্যানেল আইডি
OTP_SOURCE = -1002655780855
OTP_FORWARD_TO = 'https://t.me/+htpdu6cN1_hkZmI9'

client = TelegramClient(None, API_ID, API_HASH).start(string=STRING_SESSION)

@client.on(events.NewMessage(chats=OTP_SOURCE))
async def forward_instantly(event):
    text = event.raw_text
    # ৪ থেকে ৮ ডিজিটের নম্বর চেক করা
    if re.search(r'\b(\d{4,8})\b', text):
        cleaned_text = re.sub(r'(@\w+|https?://\S+|t\.me/\S+)', '', text).strip()
        try:
            await client.send_message(OTP_FORWARD_TO, message=cleaned_text)
            print("⚡ OTP successfully forwarded!")
        except Exception as e:
            print(f"❌ Error: {e}")

print("🚀 Bot is running on GitHub...")
client.run_until_disconnected()