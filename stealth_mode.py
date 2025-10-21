
import os
import asyncio
from pyppeteer import launch
from pyppeteer_stealth import stealth

async def main():
    # launch browser (use your own executablePath and userDataDir as needed)
    browser = await launch(
        executablePath=r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        headless=False,
        userDataDir=os.path.abspath('BROWSER_INFO'),
        args=[
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-blink-features=AutomationControlled'
        ]
    )

    # create pages (tabs)
    tab1 = await browser.newPage()
    tab2 = await browser.newPage()
    tab3 = await browser.newPage()

    # Optionally set a common user agent (a modern Chrome UA)
    ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) " \
         "AppleWebKit/537.36 (KHTML, like Gecko) " \
         "Chrome/118.0.5993.70 Safari/537.36"

    # Apply stealth + UA + navigator.webdriver removal to each page
    for p in (tab1, tab2, tab3):
        await p.setUserAgent(ua)
        # remove navigator.webdriver and any other small fingerprints before any script runs
        await p.evaluateOnNewDocument("""
            () => {
                // Overwrite the `navigator.webdriver` property to undefined
                Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
                // Chrome runtime patch
                window.chrome = window.chrome || {};
                // Permissions mock (optional)
                const originalQuery = navigator.permissions.query;
                navigator.permissions.__originalQuery = originalQuery;
                navigator.permissions.query = (parameters) => (
                    parameters.name === 'notifications' ?
                        Promise.resolve({ state: Notification.permission }) :
                        originalQuery(parameters)
                );
            }
        """)
        # apply stealth helper (this does many small evasions)
        await stealth(p)

    # name tabs
    tabs = {
        "Facebook": tab1,
        "Twitter": tab2,
        "Instagram": tab3
    }

    # now navigate all three at the same time
    await asyncio.gather(
        tabs["Facebook"].goto("https://web.facebook.com/"),
        tabs["Instagram"].goto("https://www.instagram.com/"),
        tabs["Twitter"].goto("https://x.com/home")
    )

    # ... continue with your automation ...

    await asyncio.sleep(5)
    await browser.close()

asyncio.run(main())