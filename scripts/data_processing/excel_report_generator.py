#!/usr/bin/env python3
"""
Excel Report Generator - Create professional Excel reports
Part of Awesome Python Automation
"""

from pathlib import Path
import csv
from datetime import datetime

class ExcelReportGenerator:
    """Generate Excel reports from CSV data."""
    
    def __init__(self, title="Report"):
        self.title = title
        self.data = []
        self.headers = []
    
    def load_csv(self, csv_file):
        """Load data from CSV file."""
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.headers = reader.fieldnames
            self.data = list(reader)
        print(f"Loaded {len(self.data)} rows from {csv_file}")
        return self
    
    def add_summary(self, column, operations=None):
        """Add summary statistics for a column."""
        if not operations:
            operations = ['sum', 'avg', 'min', 'max', 'count']
        
        values = [float(row[column]) for row in self.data if row.get(column)]
        
        summary = {}
        if 'sum' in operations:
            summary['sum'] = sum(values)
        if 'avg' in operations:
            summary['avg'] = sum(values) / len(values) if values else 0
        if 'min' in operations:
            summary['min'] = min(values) if values else 0
        if 'max' in operations:
            summary['max'] = max(values) if values else 0
        if 'count' in operations:
            summary['count'] = len(values)
        
        return summary
    
    def export_to_csv(self, output_file):
        """Export data to CSV (simplified Excel alternative)."""
        if not self.data:
            raise ValueError("No data to export")
        
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.headers)
            writer.writeheader()
            writer.writerows(self.data)
        
        print(f"Report saved to {output_file}")
        return output_file
    
    def generate_html_report(self, output_file):
        """Generate an HTML report (viewable in browser, printable as PDF)."""
        if not self.data:
            raise ValueError("No data to export")
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>{self.title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #333; border-bottom: 2px solid #007bff; padding-bottom: 10px; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
        th {{ background-color: #007bff; color: white; padding: 12px; text-align: left; }}
        td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
        tr:hover {{ background-color: #f5f5f5; }}
        .summary {{ background-color: #f8f9fa; padding: 20px; margin: 20px 0; border-radius: 5px; }}
        .generated {{ color: #666; font-size: 12px; margin-top: 40px; }}
    </style>
</head>
<body>
    <h1>{self.title}</h1>
    <p class="generated">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    
    <div class="summary">
        <h2>Summary</h2>
        <p>Total Records: {len(self.data)}</p>
    </div>
    
    <table>
        <thead>
            <tr>
                {''.join(f'<th>{h}</th>' for h in self.headers)}
            </tr>
        </thead>
        <tbody>
"""
        for row in self.data:
            html += "            <tr>\n"
            for h in self.headers:
                html += f"                <td>{row.get(h, '')}</td>\n"
            html += "            </tr>\n"
        
        html += """        </tbody>
    </table>
</body>
</html>"""
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"HTML report saved to {output_file}")
        return output_file

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python excel_report_generator.py <input.csv> <output.html> [--title 'Report Title']")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    title = "Data Report"
    if '--title' in sys.argv:
        idx = sys.argv.index('--title')
        if idx + 1 < len(sys.argv):
            title = sys.argv[idx + 1]
    
    generator = ExcelReportGenerator(title=title)
    generator.load_csv(input_file)
    generator.generate_html_report(output_file)
