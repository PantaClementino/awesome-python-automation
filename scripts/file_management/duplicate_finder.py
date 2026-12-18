#!/usr/bin/env python3
"""
Duplicate File Finder - Find and remove duplicate files
Part of Awesome Python Automation
"""

import os
import hashlib
from pathlib import Path
from collections import defaultdict

class DuplicateFinder:
    """Find duplicate files by content hash."""
    
    def __init__(self, directory):
        self.directory = Path(directory)
        self.duplicates = defaultdict(list)
    
    def _get_file_hash(self, filepath, chunk_size=8192):
        """Calculate MD5 hash of a file."""
        hasher = hashlib.md5()
        try:
            with open(filepath, 'rb') as f:
                while chunk := f.read(chunk_size):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except (IOError, OSError) as e:
            print(f"Error reading {filepath}: {e}")
            return None
    
    def find_duplicates(self):
        """Find all duplicate files in directory."""
        print(f"Scanning {self.directory} for duplicates...")
        
        file_count = 0
        for root, dirs, files in os.walk(self.directory):
            for filename in files:
                filepath = Path(root) / filename
                file_hash = self._get_file_hash(filepath)
                
                if file_hash:
                    self.duplicates[file_hash].append(filepath)
                    file_count += 1
        
        # Filter to only duplicates
        self.duplicates = {k: v for k, v in self.duplicates.items() if len(v) > 1}
        
        print(f"Scanned {file_count} files")
        print(f"Found {len(self.duplicates)} groups of duplicates")
        
        return self.duplicates
    
    def report_duplicates(self):
        """Print a report of duplicate files."""
        if not self.duplicates:
            print("No duplicates found!")
            return
        
        total_wasted = 0
        
        for file_hash, files in self.duplicates.items():
            print(f"\nDuplicate group (hash: {file_hash[:8]}...):")
            for i, filepath in enumerate(files):
                size = filepath.stat().st_size
                size_mb = size / (1024 * 1024)
                
                if i == 0:
                    print(f"  Original: {filepath} ({size_mb:.2f} MB)")
                else:
                    print(f"  Duplicate: {filepath} ({size_mb:.2f} MB)")
                    total_wasted += size
        
        wasted_mb = total_wasted / (1024 * 1024)
        print(f"\nTotal wasted space: {wasted_mb:.2f} MB")
        
        return self.duplicates
    
    def remove_duplicates(self, keep_first=True):
        """Remove duplicate files, keeping the first occurrence."""
        if not self.duplicates:
            print("No duplicates to remove")
            return 0
        
        removed_count = 0
        freed_space = 0
        
        for file_hash, files in self.duplicates.items():
            # Keep the first file, remove the rest
            for filepath in files[1:] if keep_first else files[:-1]:
                size = filepath.stat().st_size
                filepath.unlink()
                print(f"Removed: {filepath}")
                removed_count += 1
                freed_space += size
        
        freed_mb = freed_space / (1024 * 1024)
        print(f"\nRemoved {removed_count} duplicates")
        print(f"Freed {freed_mb:.2f} MB")
        
        return removed_count

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python duplicate_finder.py <directory> [--remove]")
        sys.exit(1)
    
    directory = sys.argv[1]
    remove = '--remove' in sys.argv
    
    finder = DuplicateFinder(directory)
    finder.find_duplicates()
    finder.report_duplicates()
    
    if remove:
        confirm = input("\nRemove duplicates? (y/N): ")
        if confirm.lower() == 'y':
            finder.remove_duplicates()
