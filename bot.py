import os
from pyrogram import Client, filters

# مسیر session
SESSION_PATH = "session/my_account.session"

# چک کن فایل session وجود داشته باشه
if not os.path.exists(SESSION_PATH):
    print("Session file موجود نیست. ابتدا create_session.py را اجرا کنید.")
    exit()

app = Client(
    "my_account",
    session_name=SESSION_PATH
)

@app.on_message(filters.text)
def reply(client, message):
    message.reply_text(f"پیام شما: {message.text}")

app.run()
