#!/usr/bin/env python3
"""
Log Analyzer - Analyze log files for patterns
Part of Awesome Python Automation
"""

import re
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime

class LogAnalyzer:
    """Analyze log files for patterns and errors."""
    
    def __init__(self, log_file):
        self.log_file = Path(log_file)
        self.lines = []
        self.errors = []
        self.warnings = []
        self.patterns = Counter()
    
    def load(self):
        """Load log file."""
        with open(self.log_file, 'r', encoding='utf-8', errors='ignore') as f:
            self.lines = f.readlines()
        print(f"Loaded {len(self.lines)} lines from {self.log_file}")
        return self
    
    def find_errors(self, error_patterns=None):
        """Find error messages in logs."""
        if not error_patterns:
            error_patterns = [
                r'ERROR',
                r'FATAL',
                r'CRITICAL',
                r'Exception',
                r'Traceback',
                r'Failed',
                r'Error:'
            ]
        
        pattern = re.compile('|'.join(error_patterns), re.IGNORECASE)
        
        for line_num, line in enumerate(self.lines, 1):
            if pattern.search(line):
                self.errors.append({
                    'line_num': line_num,
                    'content': line.strip()
                })
        
        print(f"Found {len(self.errors)} errors")
        return self.errors
    
    def find_warnings(self, warning_patterns=None):
        """Find warning messages in logs."""
        if not warning_patterns:
            warning_patterns = [
                r'WARNING',
                r'WARN',
                r'Deprecated',
                r'Caution'
            ]
        
        pattern = re.compile('|'.join(warning_patterns), re.IGNORECASE)
        
        for line_num, line in enumerate(self.lines, 1):
            if pattern.search(line):
                self.warnings.append({
                    'line_num': line_num,
                    'content': line.strip()
                })
        
        print(f"Found {len(self.warnings)} warnings")
        return self.warnings
    
    def extract_timestamps(self, timestamp_pattern=None):
        """Extract timestamps from log entries."""
        if not timestamp_pattern:
            timestamp_pattern = r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}'
        
        pattern = re.compile(timestamp_pattern)
        timestamps = []
        
        for line in self.lines:
            match = pattern.search(line)
            if match:
                timestamps.append(match.group())
        
        print(f"Extracted {len(timestamps)} timestamps")
        return timestamps
    
    def count_patterns(self, patterns=None):
        """Count occurrences of specific patterns."""
        if not patterns:
            patterns = [
                r'GET\s+\S+',
                r'POST\s+\S+',
                r'PUT\s+\S+',
                r'DELETE\s+\S+',
                r'\d{3}\s+\w+'
            ]
        
        for pattern_str in patterns:
            pattern = re.compile(pattern_str)
            for line in self.lines:
                matches = pattern.findall(line)
                for match in matches:
                    self.patterns[match] += 1
        
        print(f"Found {len(self.patterns)} unique patterns")
        return self.patterns
    
    def generate_report(self):
        """Generate a summary report."""
        report = {
            'total_lines': len(self.lines),
            'errors': len(self.errors),
            'warnings': len(self.warnings),
            'unique_patterns': len(self.patterns),
            'top_patterns': self.patterns.most_common(10)
        }
        
        print(f"\n{'='*50}")
        print(f"Log Analysis Report")
        print(f"{'='*50}")
        print(f"Total lines: {report['total_lines']}")
        print(f"Errors: {report['errors']}")
        print(f"Warnings: {report['warnings']}")
        print(f"Unique patterns: {report['unique_patterns']}")
        
        if report['top_patterns']:
            print(f"\nTop 10 patterns:")
            for pattern, count in report['top_patterns']:
                print(f"  {pattern}: {count}")
        
        return report

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python log_analyzer.py <log_file>")
        sys.exit(1)
    
    log_file = sys.argv[1]
    
    analyzer = LogAnalyzer(log_file)
    analyzer.load()
    analyzer.find_errors()
    analyzer.find_warnings()
    analyzer.count_patterns()
    analyzer.generate_report()
