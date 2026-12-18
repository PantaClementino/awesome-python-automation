#!/usr/bin/env python3
"""
Screenshot Bot - Take automated screenshots of websites
Part of Awesome Python Automation
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path
from datetime import datetime
import time

class ScreenshotBot:
    """Take automated screenshots of websites."""
    
    def __init__(self, output_dir='screenshots', headless=True):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.headless = headless
        self.driver = None
    
    def setup_driver(self):
        """Setup Chrome WebDriver."""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--window-size=1920,1080')
        
        self.driver = webdriver.Chrome(options=chrome_options)
        print("WebDriver initialized")
    
    def take_screenshot(self, url, filename=None):
        """Take a screenshot of a URL."""
        if not self.driver:
            self.setup_driver()
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            domain = url.split('//')[1].split('/')[0].replace('.', '_')
            filename = f"{domain}_{timestamp}.png"
        
        filepath = self.output_dir / filename
        
        try:
            self.driver.get(url)
            time.sleep(2)  # Wait for page to load
            self.driver.save_screenshot(str(filepath))
            print(f"✓ Screenshot saved: {filepath}")
            return filepath
        except Exception as e:
            print(f"✗ Error taking screenshot of {url}: {e}")
            return None
    
    def take_full_page_screenshot(self, url, filename=None):
        """Take a full-page screenshot (scrolls through entire page)."""
        if not self.driver:
            self.setup_driver()
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            domain = url.split('//')[1].split('/')[0].replace('.', '_')
            filename = f"{domain}_full_{timestamp}.png"
        
        filepath = self.output_dir / filename
        
        try:
            self.driver.get(url)
            time.sleep(2)
            
            # Get total height
            total_height = self.driver.execute_script("return document.body.parentNode.scrollHeight")
            viewport_height = self.driver.execute_script("return window.innerHeight")
            
            # Set window size to full height
            self.driver.set_window_size(1920, total_height)
            time.sleep(1)
            
            self.driver.save_screenshot(str(filepath))
            print(f"✓ Full page screenshot saved: {filepath}")
            return filepath
        except Exception as e:
            print(f"✗ Error: {e}")
            return None
    
    def batch_screenshots(self, urls):
        """Take screenshots of multiple URLs."""
        results = []
        for url in urls:
            filepath = self.take_screenshot(url)
            results.append({'url': url, 'filepath': filepath})
        return results
    
    def close(self):
        """Close the WebDriver."""
        if self.driver:
            self.driver.quit()
            print("WebDriver closed")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python screenshot_bot.py <url> [--full] [--output dir]")
        sys.exit(1)
    
    url = sys.argv[1]
    output_dir = 'screenshots'
    full_page = False
    
    if '--full' in sys.argv:
        full_page = True
    if '--output' in sys.argv:
        idx = sys.argv.index('--output')
        if idx + 1 < len(sys.argv):
            output_dir = sys.argv[idx + 1]
    
    bot = ScreenshotBot(output_dir=output_dir)
    
    if full_page:
        bot.take_full_page_screenshot(url)
    else:
        bot.take_screenshot(url)
    
    bot.close()
