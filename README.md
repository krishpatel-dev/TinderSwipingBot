# 🐍 Tinder Swiping Bot - Day 50

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Selenium Version](https://img.shields.io/badge/selenium-4.0+-orange.svg)](https://www.selenium.dev/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/yourusername/tinder-swipe-bot/graphs/commit-activity)

Automate your Tinder swiping with this Python script that uses Selenium to automatically like profiles. Save time and let the bot handle the swiping for you!

## 📋 Table of Contents
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Disclaimer](#-disclaimer)
- [Contributing](#-contributing)

## ✨ Features

- Automated swiping on Tinder
- Facebook login integration
- Handles popups and notifications
- Configurable delay between swipes
- Automatic handling of "It's a Match" popups
- Cookie and location permission handling

## 🛠 Prerequisites

- Python 3.8 or higher
- Chrome browser installed
- Tinder account (Facebook login required)
- Chrome WebDriver (compatible with your Chrome version)

## 📥 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/tinder-swipe-bot.git
   cd tinder-swipe-bot
   ```

2. **Set up a virtual environment (recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install selenium
   ```

4. **Download Chrome WebDriver**
   - Download the appropriate version of ChromeDriver from [here](https://sites.google.com/chromium.org/driver/)
   - Make sure it matches your Chrome browser version
   - Place the `chromedriver` executable in your system PATH or in the project directory

## 🚀 Usage

1. Edit the [Proj50_tinder_swiping_bot.py]() file and add your Facebook login credentials:
   ```python
   FB_EMAIL = "YOUR FACEBOOK LOGIN EMAIL"
   FB_PASSWORD = "YOUR FACEBOOK PASSWORD"
   ```

2. Run the script:
   ```bash
   python Proj50_tinder_swiping_bot.py
   ```

3. The bot will:
   - Open Chrome and navigate to Tinder
   - Log in using your Facebook credentials
   - Handle location and notification popups
   - Start swiping right (liking profiles)
   - Automatically close "It's a Match" popups

## 🔧 How It Works

The bot uses Selenium WebDriver to automate the Chrome browser and perform the following actions:

1. Logs into Tinder using Facebook credentials
2. Handles all necessary popups (cookies, location, notifications)
3. Automatically swipes right on profiles
4. Manages match popups
5. Runs for up to 100 swipes (Tinder's free daily limit)

## ⚠️ Disclaimer

This project is for educational purposes only. Please use it responsibly and in accordance with Tinder's Terms of Service. Automated use of Tinder may violate their terms and could result in your account being banned. Use at your own risk.

## 🤝 Contributing

Contributions are welcome! Here's how you can contribute:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

<div align="center">
  Made with ❤️ and ☕ by <b>Krish</b>
</div>