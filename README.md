# telegram-to-obsidian

A personal Telegram bot that summarizes articles and saves them directly to your Obsidian vault.

Send an article URL to the bot → AI reads and summarizes it → A formatted note appears in Obsidian.

## Features

- Summarizes articles in Traditional Chinese
- Automatically reuses existing tags from your vault (builds on your knowledge graph)
- Writes structured Markdown notes with frontmatter
- Runs locally on your Mac — no server needed, no data leaves your machine (except to Gemini API)

## Requirements

- Python 3.10+
- [Telegram Bot Token](https://t.me/BotFather)
- [Gemini API Key](https://aistudio.google.com/) (free tier is sufficient)
- Obsidian vault synced via iCloud (or any local path)

## Setup

**1. Clone and install dependencies**

```bash
git clone git@github.com:yourname/telegram-to-obsidian.git
cd telegram-to-obsidian
pip3 install -r requirements.txt
```

**2. Configure environment**

```bash
cp .env.example .env
```

Edit `.env`:

```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
OBSIDIAN_VAULT_PATH=your_obsidian_vault_path_here
```

**3. Run**

```bash
python3 main.py
```

## Usage

1. Open Telegram and find your bot
2. Send any article URL
3. The bot replies with the note title and tags when done
4. The note appears in your Obsidian vault

## Note format

```markdown
---
tags:
  - AI
  - 科技
repeat:
due_at:
source: https://example.com
date: 2026-03-09
---

# Article Title

## 重點摘要
- Key point 1
- Key point 2
- Key point 3

## 一句話總結
One-sentence summary here.
```

## Architecture

```
Telegram Bot (polling)
    ↓
Scrape article content (requests + BeautifulSoup)
    ↓
Scan existing Obsidian tags
    ↓
Gemini 2.5 Flash — generate summary + select tags
    ↓
Write .md to Obsidian vault (iCloud auto-syncs)
```
