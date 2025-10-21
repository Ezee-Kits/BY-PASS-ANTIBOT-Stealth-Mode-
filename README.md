🕵️‍♂️ Advanced Stealth Mode for Pyppeteer (Anti-Bot Detection Evasion)
Overview

This project implements an advanced stealth automation environment using Pyppeteer (the Python port of Puppeteer) enhanced with pyppeteer_stealth to effectively bypass modern anti-bot detection systems deployed by major websites such as Facebook, Instagram, Twitter (X), SportyBet, and others.

The script simulates a fully human-like browser environment, correcting and masking key browser attributes that commonly expose automation frameworks. It is designed for data scraping, automated interactions, multi-tab control, and real-time session persistence — all while remaining stealthy to anti-bot systems.

🔍 Background

Modern websites use sophisticated anti-bot systems such as Cloudflare, PerimeterX, Datadome, and reCAPTCHA v3 to detect non-human activities. These systems rely on identifying patterns and inconsistencies such as:

navigator.webdriver flag being true

Missing browser plugins or extensions

Headless browser execution

Inconsistent user-agent or rendering features

Rapid, robotic-like actions without human delays

Missing window.chrome object or unusual JavaScript fingerprints

These checks are part of what’s known as browser fingerprinting, and they allow websites to detect bots even if they simulate normal browsing patterns.

The stealth mode script provided here modifies browser properties and runtime behavior to mimic a legitimate human-controlled Chrome browser, thus preventing detection and blocking.

| Feature                           | Description                                                                          | Anti-Bot Benefit                                                                   |
| --------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| **Custom Chrome Launch**          | Uses real Chrome executable with sandbox disabled and persistent user data directory | Mimics genuine Chrome sessions, retains cookies, sessions, and device fingerprints |
| **Headless Detection Bypass**     | Removes `--headless` traces from browser context                                     | Prevents detection through headless property checks                                |
| **`navigator.webdriver` Removal** | Overwrites the property to return `undefined`                                        | Stops scripts that detect automated control                                        |
| **Fake Chrome Environment**       | Adds a simulated `window.chrome` object                                              | Passes “real Chrome” validation checks                                             |
| **Patched Permissions API**       | Redefines `navigator.permissions.query()`                                            | Prevents mismatched API behavior during permission checks                          |
| **Fake Plugins and Languages**    | Injects dummy `navigator.plugins` and `navigator.languages` values                   | Mimics real users’ multilingual and plugin setups                                  |
| **Stealth.js Layer**              | Leverages `pyppeteer_stealth` to apply dozens of micro-level evasion patches         | Covers advanced fingerprinting vectors (WebGL, WebRTC, canvas, audio, etc.)        |
| **Custom User Agent**             | Sets up modern Chrome UA                                                             | Prevents user-agent version mismatches                                             |
| **Parallel Multi-Tab Support**    | Opens and controls multiple pages concurrently                                       | Enables multi-platform automation (e.g., Facebook, Instagram, Twitter)             |
| **Session Persistence**           | Saves browser info in `BROWSER_INFO` directory                                       | Avoids repeated logins and strengthens “real-user” identity consistency            |



🧠 How It Works

The stealth mode setup strategically modifies the browser’s JavaScript environment before any web page script executes.
By doing this at the document initialization stage (evaluateOnNewDocument), the script ensures that detection logic never sees the automation fingerprints in the first place.

It combines three primary stealth layers:

Property Masking Layer

Removes or modifies all bot-identifying browser properties.

Example: setting navigator.webdriver = undefined before the page’s scripts load.

API Normalization Layer

Rewrites APIs such as permissions, plugins, and languages to behave like genuine browsers.

Prevents inconsistencies that headless browsers typically show.

Behavioral Randomization Layer

Introduces natural delays, simulated mouse movements, and randomized actions to emulate human browsing patterns (optional enhancement).

The end result is a browser environment that is behaviorally and technically indistinguishable from a real human user.

🧩 Example Use Case

Social Media Automation
Automate login, posting, and content scraping across Facebook, Instagram, and Twitter while avoiding detection or account lockouts.

Betting/Trading Bots
Used for platforms like SportyBet or Forex websites where automatic odds fetching or bet placement can trigger anti-bot measures.

Data Collection and Research
Large-scale web scraping of protected data sources (price monitoring, product listings, etc.) without getting blocked or flagged.

Testing and QA Automation
Run realistic user-flow simulations on web apps without triggering bot-based defenses during tests.

🚀 Example Code Summary
browser = await launch(
    executablePath=r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    headless=False,
    userDataDir='BROWSER_INFO',
    args=[
        '--no-sandbox',
        '--disable-setuid-sandbox',
        '--disable-blink-features=AutomationControlled'
    ]
)

# Apply stealth to every page
for page in [tab1, tab2, tab3]:
    await page.setUserAgent("Mozilla/5.0 ... Chrome/118.0.5993.70 Safari/537.36")
    await page.evaluateOnNewDocument("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
    await stealth(page)


This snippet:

Launches Chrome with sandbox and automation flags disabled.

Creates multiple pages for different platforms.

Applies stealth techniques to all pages to make them undetectable.

Navigates to sites concurrently while keeping a consistent session.

🧠 Real-Life Analogy (Layman’s Terms)

Think of your automation script as a robot trying to walk into a human-only club.
The bouncer (anti-bot system) checks for clues like:

“Do you walk like a human?”

“Do you have a heartbeat?”

“Are your fingerprints normal?”

Stealth mode is your disguise — it gives your robot:

Normal clothes (real user-agent),

A fake heartbeat (browser fingerprint),

And natural movements (mouse scrolls and typing delays).

So when the robot walks in, the bouncer (the website) can’t tell it’s not human.

🧱 Tech Stack

Language: Python 3.9+

Core Library: Pyppeteer

Stealth Middleware: pyppeteer_stealth

Browser Engine: Google Chrome / Chromium

Automation Level: Multi-tab concurrent browser control with JavaScript-level environment patching

🧩 Author

Ezee Kits
Developer, Automation Engineer & AI Enthusiast
Email: ezeekits@gmail.com

YouTube: Ezee Kits

📄 License

This project is licensed under the MIT License.
You are free to use, modify, and distribute this script for educational and research purposes, provided that proper credit is given to the author.
