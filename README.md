# clown 🤡

Reacts with 🤡 to every Telegram message from a specified user, across all your chats.

## Setup

**1. Get API credentials** from [my.telegram.org](https://my.telegram.org) → API development tools → create an app.

**2. Configure:**

```bash
cp .env.example .env
# fill in API_ID and API_HASH
```

```bash
cp config.example.json config.json
# fill in the target username(s) (no `@`)
```

**3. Install dependencies:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**4. Run:**

```bash
python3 clown.py
```

First run will ask for your phone number and a one-time code. After that, the session is saved and no login is needed.

**5. Watch it work:**

```
[14:23] annoyingperson in "Work Chat" → 🤡
[14:31] annoyingperson in "Family Group" → 🤡
[15:02] annoyingperson in DM → 🤡
```

## Notes

- Runs only while the script is active
- Won't backfill reactions for messages sent while the tool is offline
