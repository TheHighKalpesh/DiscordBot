# DiscordBot

A Python-based Discord bot that fetches economic calendar data from Econoday and automatically posts it to a Discord server.

The bot collects important economic events and displays their details using Discord embeds, making it easier to follow financial and economic updates.

## Features

- Fetches economic calendar data from Econoday.
- Extracts important economic events and their values.
- Displays information using Discord embeds.
- Automatically posts daily updates to a Discord channel.
- Includes a `/calendar` command to manually fetch the calendar.

## Technologies Used

- Python
- Discord.py
- BeautifulSoup
- Requests
- Asyncio
- Pytz

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/TheHighKalpesh/DiscordBot.git
cd DiscordBot
```

### 2. Install dependencies

```bash
pip install discord.py beautifulsoup4 requests pytz
```

### 3. Configure your Discord bot

- Create a bot through the Discord Developer Portal.
- Invite the bot to your server.
- Add the required channel ID in the code.
- Replace the placeholder Discord token with your bot token.

### 4. Run the bot

```bash
python discord_bot.py
```

## Note

This project was built to explore web scraping, Discord bot development and task scheduling using Python.
