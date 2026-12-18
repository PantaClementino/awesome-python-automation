#!/usr/bin/env python3
"""
Data Validator - Validate data against rules
Part of Awesome Python Automation
"""

import csv
import re
from pathlib import Path

class DataValidator:
    """Validate data against custom rules."""
    
    def __init__(self):
        self.rules = {}
        self.errors = []
    
    def add_rule(self, field, rule_type, **kwargs):
        """Add a validation rule for a field."""
        if field not in self.rules:
            self.rules[field] = []
        
        self.rules[field].append({
            'type': rule_type,
            **kwargs
        })
    
    def validate_email(self, email):
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_phone(self, phone):
        """Validate phone number format."""
        pattern = r'^\+?1?\d{9,15}$'
        return re.match(pattern, phone) is not None
    
    def validate_required(self, value):
        """Check if value is not empty."""
        return value is not None and str(value).strip() != ''
    
    def validate_length(self, value, min_length=None, max_length=None):
        """Validate string length."""
        length = len(str(value))
        if min_length and length < min_length:
            return False
        if max_length and length > max_length:
            return False
        return True
    
    def validate_range(self, value, min_value=None, max_value=None):
        """Validate numeric range."""
        try:
            num = float(value)
            if min_value is not None and num < min_value:
                return False
            if max_value is not None and num > max_value:
                return False
            return True
        except (ValueError, TypeError):
            return False
    
    def validate_regex(self, value, pattern):
        """Validate against regex pattern."""
        return re.match(pattern, str(value)) is not None
    
    def validate_row(self, row, row_num):
        """Validate a single row against all rules."""
        row_errors = []
        
        for field, rules in self.rules.items():
            value = row.get(field, '')
            
            for rule in rules:
                rule_type = rule['type']
                is_valid = True
                
                if rule_type == 'required':
                    is_valid = self.validate_required(value)
                elif rule_type == 'email':
                    if value:  # Only validate if not empty
                        is_valid = self.validate_email(value)
                elif rule_type == 'phone':
                    if value:
                        is_valid = self.validate_phone(value)
                elif rule_type == 'length':
                    is_valid = self.validate_length(
                        value,
                        min_length=rule.get('min'),
                        max_length=rule.get('max')
                    )
                elif rule_type == 'range':
                    is_valid = self.validate_range(
                        value,
                        min_value=rule.get('min'),
                        max_value=rule.get('max')
                    )
                elif rule_type == 'regex':
                    is_valid = self.validate_regex(value, rule['pattern'])
                
                if not is_valid:
                    error_msg = f"Row {row_num}, Field '{field}': Invalid value '{value}' (rule: {rule_type})"
                    row_errors.append(error_msg)
        
        return row_errors
    
    def validate_file(self, csv_file):
        """Validate an entire CSV file."""
        self.errors = []
        
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (1 is header)
                row_errors = self.validate_row(row, row_num)
                self.errors.extend(row_errors)
        
        return self.get_report()
    
    def get_report(self):
        """Generate validation report."""
        report = {
            'total_errors': len(self.errors),
            'errors': self.errors,
            'is_valid': len(self.errors) == 0
        }
        
        print(f"\nValidation Report")
        print(f"{'='*50}")
        print(f"Total errors: {report['total_errors']}")
        print(f"Status: {'✓ VALID' if report['is_valid'] else '✗ INVALID'}")
        
        if self.errors:
            print(f"\nErrors:")
            for error in self.errors[:10]:  # Show first 10 errors
                print(f"  - {error}")
            if len(self.errors) > 10:
                print(f"  ... and {len(self.errors) - 10} more errors")
        
        return report

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python data_validator.py <input.csv>")
        print("\nExample:")
        print("  validator = DataValidator()")
        print("  validator.add_rule('email', 'required')")
        print("  validator.add_rule('email', 'email')")
        print("  validator.add_rule('age', 'range', min=18, max=100)")
        print("  validator.validate_file('data.csv')")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    
    # Example validation rules
    validator = DataValidator()
    validator.add_rule('email', 'required')
    validator.add_rule('email', 'email')
    
    report = validator.validate_file(csv_file)
