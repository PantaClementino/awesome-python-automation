#!/usr/bin/env python3
"""
Link Checker - Check for broken links on a website
Part of Awesome Python Automation
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import time

class LinkChecker:
    """Check all links on a website for broken links."""
    
    def __init__(self, base_url, max_pages=50):
        self.base_url = base_url
        self.max_pages = max_pages
        self.domain = urlparse(base_url).netloc
        self.visited = set()
        self.broken_links = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; LinkChecker/1.0)'
        })
    
    def check_url(self, url):
        """Check if a URL is accessible."""
        try:
            response = self.session.head(url, timeout=10, allow_redirects=True)
            if response.status_code >= 400:
                return {'url': url, 'status': response.status_code, 'error': 'HTTP Error'}
            return {'url': url, 'status': response.status_code, 'error': None}
        except requests.RequestException as e:
            return {'url': url, 'status': 0, 'error': str(e)}
    
    def extract_links(self, url):
        """Extract all links from a page."""
        try:
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            links = set()
            for a in soup.find_all('a', href=True):
                href = a['href']
                absolute_url = urljoin(url, href)
                
                # Only check links on the same domain
                if urlparse(absolute_url).netloc == self.domain:
                    links.add(absolute_url.split('#')[0])  # Remove fragments
            
            return links
        except requests.RequestException:
            return set()
    
    def crawl(self):
        """Crawl the website and check all links."""
        print(f"Starting link check for {self.base_url}")
        print(f"Max pages: {self.max_pages}")
        print()
        
        queue = deque([self.base_url])
        
        while queue and len(self.visited) < self.max_pages:
            url = queue.popleft()
            
            if url in self.visited:
                continue
            
            self.visited.add(url)
            print(f"[{len(self.visited)}/{self.max_pages}] Checking: {url}")
            
            # Check the page itself
            result = self.check_url(url)
            if result['error']:
                self.broken_links.append(result)
                print(f"  ✗ BROKEN: {result['error']}")
            else:
                print(f"  ✓ OK ({result['status']})")
            
            # Extract and queue new links
            new_links = self.extract_links(url)
            for link in new_links:
                if link not in self.visited:
                    queue.append(link)
            
            time.sleep(0.5)  # Be polite
        
        return self.get_report()
    
    def get_report(self):
        """Generate a report of the link check."""
        report = {
            'base_url': self.base_url,
            'pages_checked': len(self.visited),
            'broken_links': len(self.broken_links),
            'broken_list': self.broken_links
        }
        
        print(f"\n{'='*50}")
        print(f"Link Check Report")
        print(f"{'='*50}")
        print(f"Pages checked: {report['pages_checked']}")
        print(f"Broken links: {report['broken_links']}")
        
        if self.broken_links:
            print(f"\nBroken Links:")
            for link in self.broken_links:
                print(f"  ✗ {link['url']} - {link['error']}")
        
        return report

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python link_checker.py <url> [--max-pages 50]")
        sys.exit(1)
    
    url = sys.argv[1]
    max_pages = 50
    
    if '--max-pages' in sys.argv:
        idx = sys.argv.index('--max-pages')
        if idx + 1 < len(sys.argv):
            max_pages = int(sys.argv[idx + 1])
    
    checker = LinkChecker(url, max_pages=max_pages)
    checker.crawl()
