#!/usr/bin/env python3
"""
Batch File Renamer - Rename multiple files with patterns
Part of Awesome Python Automation
"""

import os
import re
from pathlib import Path
from datetime import datetime

class BatchRenamer:
    """Rename multiple files using various patterns."""
    
    def __init__(self, directory):
        self.directory = Path(directory)
        self.changes = []
    
    def preview_rename(self, pattern, prefix='', suffix='', start_num=1, 
                       date_format=None, lowercase=False, replace_spaces=False):
        """Preview renaming without making changes."""
        self.changes = []
        files = sorted([f for f in self.directory.iterdir() if f.is_file()])
        
        for i, file_path in enumerate(files, start=start_num):
            new_name = self._generate_name(
                file_path, pattern, prefix, suffix, 
                i, date_format, lowercase, replace_spaces
            )
            self.changes.append({
                'old': file_path.name,
                'new': new_name,
                'path': file_path
            })
        
        return self.changes
    
    def _generate_name(self, file_path, pattern, prefix, suffix, 
                       num, date_format, lowercase, replace_spaces):
        """Generate new filename based on pattern."""
        stem = file_path.stem
        ext = file_path.suffix
        
        if pattern == 'sequential':
            name = f"{prefix}{num:04d}{suffix}"
        elif pattern == 'date_prefix':
            date_str = datetime.now().strftime(date_format or '%Y%m%d')
            name = f"{prefix}{date_str}_{stem}{suffix}"
        elif pattern == 'lowercase':
            name = f"{prefix}{stem.lower()}{suffix}"
        elif pattern == 'snake_case':
            name = f"{prefix}{re.sub(r'[^a-zA-Z0-9]', '_', stem).lower()}{suffix}"
        elif pattern == 'keep_original':
            name = f"{prefix}{stem}{suffix}"
        else:
            name = f"{prefix}{stem}{suffix}"
        
        if lowercase:
            name = name.lower()
        if replace_spaces:
            name = name.replace(' ', '_')
        
        return name + ext
    
    def execute_rename(self, dry_run=False):
        """Execute the renaming operation."""
        if not self.changes:
            raise ValueError("Run preview_rename() first")
        
        renamed = 0
        errors = 0
        
        for change in self.changes:
            old_path = change['path']
            new_path = old_path.parent / change['new']
            
            if dry_run:
                print(f"  [DRY RUN] {change['old']} -> {change['new']}")
                renamed += 1
                continue
            
            try:
                if new_path.exists():
                    print(f"  [SKIP] {change['new']} already exists")
                    errors += 1
                    continue
                
                old_path.rename(new_path)
                print(f"  ✓ {change['old']} -> {change['new']}")
                renamed += 1
            except OSError as e:
                print(f"  ✗ Error renaming {change['old']}: {e}")
                errors += 1
        
        print(f"\nRenamed: {renamed}, Errors: {errors}")
        return renamed, errors

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python batch_renamer.py <directory> <pattern> [options]")
        print("\nPatterns: sequential, date_prefix, lowercase, snake_case, keep_original")
        print("\nOptions:")
        print("  --prefix TEXT    Add prefix to filenames")
        print("  --suffix TEXT    Add suffix to filenames")
        print("  --start NUM      Starting number (default: 1)")
        print("  --lowercase      Convert to lowercase")
        print("  --no-spaces      Replace spaces with underscores")
        print("  --dry-run        Preview without making changes")
        sys.exit(1)
    
    directory = sys.argv[1]
    pattern = sys.argv[2]
    
    prefix = suffix = ''
    start_num = 1
    lowercase = replace_spaces = dry_run = False
    
    i = 3
    while i < len(sys.argv):
        if sys.argv[i] == '--prefix' and i + 1 < len(sys.argv):
            prefix = sys.argv[i + 1]; i += 2
        elif sys.argv[i] == '--suffix' and i + 1 < len(sys.argv):
            suffix = sys.argv[i + 1]; i += 2
        elif sys.argv[i] == '--start' and i + 1 < len(sys.argv):
            start_num = int(sys.argv[i + 1]); i += 2
        elif sys.argv[i] == '--lowercase':
            lowercase = True; i += 1
        elif sys.argv[i] == '--no-spaces':
            replace_spaces = True; i += 1
        elif sys.argv[i] == '--dry-run':
            dry_run = True; i += 1
        else:
            i += 1
    
    renamer = BatchRenamer(directory)
    changes = renamer.preview_rename(pattern, prefix, suffix, start_num, 
                                     lowercase=lowercase, replace_spaces=replace_spaces)
    
    print(f"Found {len(changes)} files to rename:\n")
    for change in changes:
        print(f"  {change['old']} -> {change['new']}")
    
    if not dry_run:
        confirm = input(f"\nRename {len(changes)} files? (y/N): ")
        if confirm.lower() == 'y':
            renamer.execute_rename()
    else:
        print("\n[DRY RUN - no changes made]")
