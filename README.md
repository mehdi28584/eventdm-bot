# eventdm-bot
EventDM is an open-source Discord utility bot designed for event notifications, server auditing, and administrative messaging. It focuses on transparency, permission checks, and abuse prevention, with logging and owner controls built in.

# EventDM Bot

EventDM is an open-source Discord bot built to help server administrators
manage event notifications, perform controlled direct messaging, and
monitor bot usage across servers.

The project emphasizes permission checks, logging, and owner-level controls
to reduce misuse and improve transparency.

---

## ✨ Features

• Admin-only slash commands  
• Direct message utilities (single or selected members)  
• Server join logging with invite creation  
• Owner-only emergency leave command  
• Permission validation on every command  
• Designed for event announcements and server utilities  

---

## 🔐 Permissions & Safety

This bot is intentionally restricted:

• Only administrators can use messaging commands  
• Only the bot owner can force the bot to leave a server  
• Server join activity is logged  
• No automatic background messaging  
• No self-bypassing or exploit behavior  

Using this bot to violate Discord’s Terms of Service is not supported.

---

## ⚠️ Important Notice

Discord enforces strict anti-spam policies.

Mass or unsolicited direct messaging can result in:
• Bot quarantine
• API restrictions
• Account or application suspension

This project is provided for **educational and administrative use only**.
You are responsible for how you deploy and operate it.

---

## 🛠️ Setup

1. Install Python 3.10+
2. Install dependencies:
   pip install -U discord.py
3. Paste your bot token into the code
4. Run:
   python bot.py
5. Sync slash commands and invite the bot with proper permissions

---

## 📂 Project Structure

bot.py   → main bot file  
README.md  
LICENSE  

---

## 🤝 Contributing

Pull requests are welcome.
Bug fixes, refactors, and safety improvements are encouraged.

---

## 📄 Disclaimer

This software is provided "as is", without warranty of any kind.
The author is not responsible for misuse, abuse, or violations of platform rules.
