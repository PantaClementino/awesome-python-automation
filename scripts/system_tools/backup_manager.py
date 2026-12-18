#!/usr/bin/env python3
"""
Smart Backup Manager - Automated backup with compression
Part of Awesome Python Automation
"""

import os
import shutil
import zipfile
from pathlib import Path
from datetime import datetime

class BackupManager:
    """Create automated backups with compression and rotation."""
    
    def __init__(self, source_dir, backup_dir, max_backups=5):
        self.source_dir = Path(source_dir)
        self.backup_dir = Path(backup_dir)
        self.max_backups = max_backups
        self.backup_dir.mkdir(parents=True, exist_ok=True)
    
    def create_backup(self, compress=True, exclude_patterns=None):
        """Create a backup of the source directory."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"backup_{timestamp}"
        
        if compress:
            backup_path = self.backup_dir / f"{backup_name}.zip"
            self._create_compressed_backup(backup_path, exclude_patterns)
        else:
            backup_path = self.backup_dir / backup_name
            shutil.copytree(self.source_dir, backup_path)
        
        print(f"Backup created: {backup_path}")
        
        # Rotate old backups
        self._rotate_backups()
        
        return backup_path
    
    def _create_compressed_backup(self, backup_path, exclude_patterns=None):
        """Create a compressed ZIP backup."""
        with zipfile.ZipFile(backup_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(self.source_dir):
                for file in files:
                    file_path = Path(root) / file
                    
                    # Check exclusions
                    if exclude_patterns:
                        skip = False
                        for pattern in exclude_patterns:
                            if pattern in str(file_path):
                                skip = True
                                break
                        if skip:
                            continue
                    
                    arcname = file_path.relative_to(self.source_dir)
                    zipf.write(file_path, arcname)
    
    def _rotate_backups(self):
        """Remove old backups exceeding max_backups."""
        backups = sorted(self.backup_dir.glob('backup_*'), reverse=True)
        
        if len(backups) > self.max_backups:
            for old_backup in backups[self.max_backups:]:
                if old_backup.is_file():
                    old_backup.unlink()
                else:
                    shutil.rmtree(old_backup)
                print(f"Removed old backup: {old_backup}")
    
    def list_backups(self):
        """List all available backups."""
        backups = sorted(self.backup_dir.glob('backup_*'))
        
        print(f"Available backups ({len(backups)}):")
        for backup in backups:
            size = backup.stat().st_size if backup.is_file() else sum(f.stat().st_size for f in backup.rglob('*') if f.is_file())
            size_mb = size / (1024 * 1024)
            print(f"  {backup.name} ({size_mb:.2f} MB)")
        
        return backups
    
    def restore_backup(self, backup_name, target_dir=None):
        """Restore a backup to target directory."""
        backup_path = self.backup_dir / backup_name
        target_dir = Path(target_dir) if target_dir else self.source_dir
        
        if not backup_path.exists():
            raise ValueError(f"Backup not found: {backup_name}")
        
        if backup_path.suffix == '.zip':
            with zipfile.ZipFile(backup_path, 'r') as zipf:
                zipf.extractall(target_dir)
        else:
            shutil.copytree(backup_path, target_dir, dirs_exist_ok=True)
        
        print(f"Restored {backup_name} to {target_dir}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python backup_manager.py <command> [options]")
        print("\nCommands:")
        print("  create <source> <backup_dir>  - Create a new backup")
        print("  list <backup_dir>             - List available backups")
        print("  restore <backup> <target_dir> - Restore a backup")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == 'create' and len(sys.argv) >= 4:
        source = sys.argv[2]
        backup_dir = sys.argv[3]
        manager = BackupManager(source, backup_dir)
        manager.create_backup()
    
    elif command == 'list' and len(sys.argv) >= 3:
        backup_dir = sys.argv[2]
        manager = BackupManager('.', backup_dir)
        manager.list_backups()
    
    elif command == 'restore' and len(sys.argv) >= 4:
        backup_name = sys.argv[2]
        target_dir = sys.argv[3]
        manager = BackupManager('.', '.')
        manager.restore_backup(backup_name, target_dir)
    
    else:
        print("Invalid command or missing arguments")
