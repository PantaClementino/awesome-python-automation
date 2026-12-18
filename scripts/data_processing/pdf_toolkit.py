#!/usr/bin/env python3
"""
PDF Toolkit - Manipulate PDF files
Part of Awesome Python Automation
"""

from pathlib import Path
import subprocess
import sys

class PDFToolkit:
    """Manipulate PDF files with common operations."""
    
    def __init__(self):
        self.check_dependencies()
    
    def check_dependencies(self):
        """Check if required tools are installed."""
        try:
            subprocess.run(['pdftk', '--version'], capture_output=True, check=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("Warning: pdftk not found. Install with: sudo apt-get install pdftk")
    
    def merge_pdfs(self, input_files, output_file):
        """Merge multiple PDF files into one."""
        cmd = ['pdftk'] + input_files + ['cat', 'output', output_file]
        subprocess.run(cmd, check=True)
        print(f"Merged {len(input_files)} PDFs into {output_file}")
    
    def split_pdf(self, input_file, output_dir):
        """Split PDF into individual pages."""
        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True)
        
        output_pattern = str(output_dir / 'page_%02d.pdf')
        cmd = ['pdftk', input_file, 'burst', 'output', output_pattern]
        subprocess.run(cmd, check=True)
        print(f"Split {input_file} into {output_dir}")
    
    def extract_pages(self, input_file, pages, output_file):
        """Extract specific pages from PDF."""
        cmd = ['pdftk', input_file, 'cat', pages, 'output', output_file]
        subprocess.run(cmd, check=True)
        print(f"Extracted pages {pages} to {output_file}")
    
    def rotate_pdf(self, input_file, output_file, rotation='1-endright'):
        """Rotate all pages in PDF."""
        cmd = ['pdftk', input_file, 'cat', rotation, 'output', output_file]
        subprocess.run(cmd, check=True)
        print(f"Rotated {input_file} -> {output_file}")
    
    def add_watermark(self, input_file, watermark_file, output_file):
        """Add watermark to PDF."""
        cmd = ['pdftk', input_file, 'stamp', watermark_file, 'output', output_file]
        subprocess.run(cmd, check=True)
        print(f"Added watermark to {output_file}")
    
    def get_pdf_info(self, input_file):
        """Get PDF metadata."""
        cmd = ['pdftk', input_file, 'dump_data']
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout

if __name__ == "__main__":
    print("PDF Toolkit")
    print("=" * 50)
    print("\nUsage Example:")
    print("```python")
    print("toolkit = PDFToolkit()")
    print("")
    print("# Merge PDFs")
    print("toolkit.merge_pdfs(['file1.pdf', 'file2.pdf'], 'merged.pdf')")
    print("")
    print("# Split PDF")
    print("toolkit.split_pdf('document.pdf', 'output_folder')")
    print("")
    print("# Extract pages")
    print("toolkit.extract_pages('document.pdf', '1-5', 'pages_1-5.pdf')")
    print("")
    print("# Rotate PDF")
    print("toolkit.rotate_pdf('input.pdf', 'rotated.pdf', '1-endright')")
    print("```")
