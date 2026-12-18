#!/usr/bin/env python3
"""
Simple Web Scraper - Extract data from websites
Part of Awesome Python Automation
"""

import requests
from bs4 import BeautifulSoup
import json
import csv
from urllib.parse import urljoin, urlparse

class SimpleScraper:
    """A simple, ethical web scraper for learning purposes."""
    
    def __init__(self, base_url, delay=1):
        self.base_url = base_url
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; SimpleScraper/1.0)'
        })
    
    def fetch_page(self, url):
        """Fetch a single page."""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def extract_links(self, html, base_url):
        """Extract all links from HTML."""
        soup = BeautifulSoup(html, 'html.parser')
        links = []
        
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            absolute_url = urljoin(base_url, href)
            text = a_tag.get_text(strip=True)
            links.append({'url': absolute_url, 'text': text})
        
        return links
    
    def extract_headings(self, html):
        """Extract all headings from HTML."""
        soup = BeautifulSoup(html, 'html.parser')
        headings = []
        
        for level in range(1, 7):
            for h in soup.find_all(f'h{level}'):
                headings.append({
                    'level': level,
                    'text': h.get_text(strip=True)
                })
        
        return headings
    
    def extract_images(self, html, base_url):
        """Extract all images from HTML."""
        soup = BeautifulSoup(html, 'html.parser')
        images = []
        
        for img in soup.find_all('img', src=True):
            src = urljoin(base_url, img['src'])
            alt = img.get('alt', '')
            images.append({'src': src, 'alt': alt})
        
        return images
    
    def scrape_page(self, url):
        """Scrape a single page for all data."""
        html = self.fetch_page(url)
        if not html:
            return None
        
        return {
            'url': url,
            'links': self.extract_links(html, url),
            'headings': self.extract_headings(html),
            'images': self.extract_images(html, url)
        }
    
    def save_to_json(self, data, filename):
        """Save scraped data to JSON file."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Data saved to {filename}")
    
    def save_to_csv(self, data, filename, data_type='links'):
        """Save scraped data to CSV file."""
        if not data or data_type not in data:
            print("No data to save")
            return
        
        items = data[data_type]
        if not items:
            print(f"No {data_type} found")
            return
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=items[0].keys())
            writer.writeheader()
            writer.writerows(items)
        
        print(f"Data saved to {filename}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python simple_scraper.py <url> [--json output.json] [--csv output.csv]")
        sys.exit(1)
    
    url = sys.argv[1]
    
    scraper = SimpleScraper(url)
    print(f"Scraping {url}...")
    
    data = scraper.scrape_page(url)
    
    if data:
        print(f"\nFound:")
        print(f"  - {len(data['links'])} links")
        print(f"  - {len(data['headings'])} headings")
        print(f"  - {len(data['images'])} images")
        
        # Save based on arguments
        if '--json' in sys.argv:
            idx = sys.argv.index('--json')
            if idx + 1 < len(sys.argv):
                scraper.save_to_json(data, sys.argv[idx + 1])
        
        if '--csv' in sys.argv:
            idx = sys.argv.index('--csv')
            if idx + 1 < len(sys.argv):
                scraper.save_to_csv(data, sys.argv[idx + 1], 'links')
    else:
        print("Failed to scrape page")
