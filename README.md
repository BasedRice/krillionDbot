# krillionDbot

A Discord bot that picks up Krillion scores pasted in chat and keeps a daily
leaderboard and the all-time record.

```
Krillion #90 🦐
225

🏮🫧🫧⬛🐟🐟🦑
```

## What it does

- **Picks up scores** in one watched channel per server and reacts ✅ to each one it saves.
- **First post counts.** A player's second post for the same puzzle gets 🔁 and is ignored. Edits don't change a score.
- **Checks the math.** Each tile is worth fixed points (🫧 10, 🐟 30, 🦑 60, 🏮 85, ⬛ 0). If the emoji row
  doesn't add up to the posted score, the post gets ⚠️. It still counts, but it isn't announced, and an admin can
  remove it. Rows with an unknown tile skip the check (the bot logs the tile so it can be added in
  `krillion/parsing.py`).
- **A "day" is a puzzle number**, so #90's board is everyone's #90 scores, whenever they posted.
- **Announces only big moments**: someone takes the lead on today's puzzle, matches the all-time record, or breaks it.
- **Final results** for the day's puzzle go out every night at midnight Eastern time. If the bot was off or the PC
  was asleep at midnight, they go out as soon as it's back.
- **Catches up.** On the first `/krillion setchannel` it imports the channel's whole history (no reactions).
  After every restart it reads anything posted while it was offline and reacts to those.

## Commands

| Command | Who | What |
|---|---|---|
| `/leaderboard [puzzle]` | everyone | Board for the newest puzzle, or any puzzle number |
| `/alltime` | everyone | All-time record and top 10 players, each with their best score |
| `/stats [user]` | everyone | Runs, average, best, daily wins, streaks |
| `/l` | everyone | Link to play Krillion (krillion.io) |
| `/krillion setchannel [channel]` | Manage Server | Watch a channel and import its history |
| `/krillion remove <user> <puzzle>` | Manage Server | Delete a bad or fake score |
| `/krillion asterisk <user> <puzzle> [note]` | Manage Server | Keep a score but mark it with * and a footnote (leave the note empty to take the * off) |
| `/krillion rescan` | Manage Server | Re-read the watched channel's history |

## What's in this repo

| File | What it is |
|---|---|
| `bot.py` | The bot itself: reads scores, runs the slash commands, posts the nightly results |
| `krillion/parsing.py` | Reads a pasted Krillion score and checks it against the emoji row |
| `krillion/storage.py` | The scores database (SQLite) |
| `krillion/boards.py` | Builds the leaderboards, stats cards and announcements |
| `background.py` | Runs the bot with no window and restarts it if it stops |
| `run_bot.bat` | First-time setup, or runs the bot in a visible window |
| `start_background.bat` | Starts the bot in the background |
| `stop_background.bat` | Stops the background bot |
| `view_log.bat` | Opens the background bot's log |
| `install_autostart.ps1` | Starts the bot by itself when you log in to Windows |
| `.env.example` | Settings template. It's copied to `.env`, where your bot token goes |
| `requirements.txt` | The Python packages the bot needs |
| `tests/` | Automated tests |
| `.gitignore` | Keeps secrets (`.env`) and local files out of git |
| `.gitattributes` | Keeps the `.bat` files in Windows line endings |

## Setup

You need a Windows PC with **Python 3.11 or newer** (https://www.python.org/downloads/). In the installer, tick
**Add python.exe to PATH**. To invite the bot, you or the server owner needs the **Manage Server** permission.

1. **Get the code.** Run `git clone https://github.com/BasedRice/krillionDbot.git`, or on GitHub use
   **Code → Download ZIP** and unzip it.
2. **Create the bot.** Go to https://discord.com/developers/applications, click **New Application**, and name it.
3. **Get the token and turn on Message Content Intent.** On the **Bot** tab, click **Reset Token** and copy the
   token. Lower on the same tab, under *Privileged Gateway Intents*, turn on **Message Content Intent** and save.
   Without it the bot can't read scores.
4. **Invite it.** Go to **OAuth2 → URL Generator**:
   - Scopes: `bot` and `applications.commands`
   - Bot permissions: View Channels, Send Messages, Read Message History, Add Reactions, Embed Links

   Open the generated URL, pick your server, and click **Authorize**. If you don't have Manage Server, send the URL
   to someone who does.
5. **First start.** Double-click `run_bot.bat`. It installs what it needs (about a minute), creates a `.env` file,
   and stops with "No bot token yet".
6. **Add the token.** Open `.env` in Notepad, paste the token after `DISCORD_TOKEN=`, and save. Leave the other
   settings alone: final results go out at midnight Eastern time wherever the PC is.
7. **Start it.** Double-click `start_background.bat`. The bot runs in the background with no window, and the
   script tells you once it's online, or why it couldn't start.
8. **Point it at the channel.** In the Krillion channel, type `/krillion setchannel`. It imports the old scores and
   says how many it found.

### Running in the background

| File | What it does |
|---|---|
| `start_background.bat` | Starts the bot in the background (no window, nothing on the taskbar) |
| `stop_background.bat` | Stops it |
| `view_log.bat` | Opens the bot's log in Notepad, to see what it's been doing |
| `run_bot.bat` | Runs it in a visible window instead, handy for watching it live. Closing the window stops it |

In the background, the bot restarts by itself 30 seconds after it stops (a crash, or no internet yet). Only one copy
can run at a time, so starting it again while it's running just says so.

**Start it automatically with Windows (optional).** Run this once in PowerShell, from the bot's folder:

```
powershell -ExecutionPolicy Bypass -File install_autostart.ps1
```

From then on the bot starts in the background by itself about 20 seconds after you log in to Windows. To undo it,
run the same command with `-Remove` on the end.

The token is the bot's password. Never post it anywhere and never commit `.env`. If it leaks, click **Reset Token**
and paste the new one into `.env`.

On Mac or Linux, run these commands instead of `run_bot.bat`:
`python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && cp .env.example .env`, edit `.env`, and then
run `.venv/bin/python bot.py`.

### Troubleshooting

- **"Discord rejected the token"**: reset the token on the Bot tab and paste the new one into `.env`.
- **"Turn on Message Content Intent"**: see step 3, then start the bot again.
- **Slash commands don't show up**: give it a minute, then press Ctrl+R in Discord to reload.
- **Bot shows offline**: the PC has to be on with you logged in. Run `start_background.bat`; if it can't start, it
  shows why (`view_log.bat` has the full story). When the bot is back, it catches up on any scores posted while it
  was off, plus any final results it missed.
- **"krillionDbot is already running"**: it's already on, in the background or in a `run_bot.bat` window.

## Settings (`.env`)

| Setting | Default | Meaning |
|---|---|---|
| `DISCORD_TOKEN` | none | Bot token (step 2) |
| `TIMEZONE` | `America/New_York` | Timezone for the daily results post |
| `RESULTS_TIME` | `00:00` | When final results go out (24-hour clock). A morning time still posts yesterday's puzzle |
| `VERIFY_SCORES` | `true` | Flag scores whose emoji row doesn't add up |
| `DB_PATH` | `%LOCALAPPDATA%\krillionDbot\krillion.db` | Score database. It's kept outside OneDrive on purpose |

## Tests

```bash
.venv/Scripts/python.exe -m unittest discover -s tests -t .
```
