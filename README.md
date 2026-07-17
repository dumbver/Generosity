# Simple ^help Discord Bot

A bot with one command, `^help`, that shows a category menu (buttons).
Clicking a button shows that category's info privately to the clicker.

## Setup

### 1. Create the bot on Discord's developer portal
1. Go to https://discord.com/developers/applications
2. Click **New Application**, name it whatever you want
3. Go to the **Bot** tab → **Reset Token** → copy the token (keep it secret!)
4. On the same Bot tab, scroll to **Privileged Gateway Intents** and enable
   **Message Content Intent** (needed so the bot can read "^help")
5. Go to **OAuth2 → URL Generator**:
   - Scopes: check `bot`
   - Bot Permissions: check `Send Messages`, `Embed Links`, `Read Message History`
   - Copy the generated URL, open it, and invite the bot to your server

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your token
Copy `.env.example` to `.env` and paste your token in:
```
DISCORD_TOKEN=your_actual_token_here
```

### 4. Edit the categories
Open `bot.py` and edit the `CATEGORIES` dictionary near the top.

There are two kinds of entries:
- **Leaf** (no `subcategories` key) — clicking it shows content right away.
  Used for `sports` and `others` in the current setup.
- **Parent** (has a `subcategories` key) — clicking it opens a *second*
  dropdown listing its sub-categories, and picking one of those shows the
  content. Used for `all_purpose`, `anime`, `books`, `emulators`, `games`,
  `mobile`, `movies_tv`, `music`, `software`, and `tools`.

For every parent category, rename each `"Sub-category N"` label and fill in
its `content` with your own text/links. Discord limits: dropdown option
descriptions must be ≤ 100 characters, and each dropdown can hold at most
25 options.

### 5. Run it
```bash
python bot.py
```

If it connects, you'll see `Logged in as YourBotName#1234` in the terminal.
Then in your server, type `^help`.

## Notes
- The bot needs to stay running for it to respond — for 24/7 uptime you'd
  eventually host it somewhere (a VPS, Railway, Replit, etc.) rather than
  running it on your own machine.
- Button responses are "ephemeral" (only visible to whoever clicked) so the
  channel doesn't get cluttered — remove `ephemeral=True` in `bot.py` if you
  want them public instead.
- Never share your bot token or commit `.env` to a public repo.
