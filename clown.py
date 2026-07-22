import asyncio
import json
import os
from datetime import datetime

from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.tl.functions.messages import SendReactionRequest
from telethon.tl.types import ReactionEmoji

load_dotenv()

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]

with open("config.json") as f:
    config = json.load(f)

targets = {u.lower().lstrip("@") for u in config["targets"]}

client = TelegramClient("clown_session", API_ID, API_HASH)


@client.on(events.NewMessage())
async def handler(event):
    sender = await event.get_sender()
    if not sender or not getattr(sender, "username", None):
        return
    if sender.username.lower() not in targets:
        return

    chat = await event.get_chat()
    chat_name = (
        getattr(chat, "title", None)
        or getattr(chat, "username", None)
        or "DM"
    )

    try:
        await client(
            SendReactionRequest(
                peer=event.chat_id,
                msg_id=event.message.id,
                reaction=[ReactionEmoji(emoticon="🤡")],
            )
        )
        ts = datetime.now().strftime("%H:%M")
        print(f'[{ts}] {sender.username} in "{chat_name}" → 🤡')
    except Exception as e:
        print(f"[!] Could not react: {e}")


async def main():
    await client.start()
    me = await client.get_me()
    name = me.username or me.first_name
    print(f"✓ Logged in as {name}. Session saved to clown_session.session")
    print(f"🤡 Watching for messages from: {', '.join(targets)}")
    print("   (Ctrl+C to stop)\n")
    await client.run_until_disconnected()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
