#!/usr/bin/env python3
"""
Auto File Organizer - Automatically organize files by type
Part of Awesome Python Automation
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

class FileOrganizer:
    """Organize files into folders based on their extensions."""
    
    CATEGORIES = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
        'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c'],
        'Data': ['.csv', '.json', '.xml', '.xlsx', '.xls', '.sql'],
    }
    
    def __init__(self, source_dir, move_files=True):
        self.source_dir = Path(source_dir)
        self.move_files = move_files
        
    def get_category(self, file_path):
        """Determine category based on file extension."""
        ext = file_path.suffix.lower()
        for category, extensions in self.CATEGORIES.items():
            if ext in extensions:
                return category
        return 'Other'
    
    def organize(self):
        """Organize all files in the source directory."""
        if not self.source_dir.exists():
            raise ValueError(f"Directory not found: {self.source_dir}")
        
        organized_count = 0
        
        for file_path in self.source_dir.iterdir():
            if file_path.is_file():
                category = self.get_category(file_path)
                target_dir = self.source_dir / category
                target_dir.mkdir(exist_ok=True)
                
                target_path = target_dir / file_path.name
                
                # Handle duplicate filenames
                counter = 1
                while target_path.exists():
                    stem = file_path.stem
                    suffix = file_path.suffix
                    target_path = target_dir / f"{stem}_{counter}{suffix}"
                    counter += 1
                
                if self.move_files:
                    shutil.move(str(file_path), str(target_path))
                    print(f"Moved: {file_path.name} -> {category}/")
                else:
                    shutil.copy2(str(file_path), str(target_path))
                    print(f"Copied: {file_path.name} -> {category}/")
                
                organized_count += 1
        
        return organized_count

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python auto_organizer.py <directory> [--copy]")
        sys.exit(1)
    
    source = sys.argv[1]
    move = '--copy' not in sys.argv
    
    organizer = FileOrganizer(source, move_files=move)
    count = organizer.organize()
    print(f"\nOrganized {count} files successfully!")
