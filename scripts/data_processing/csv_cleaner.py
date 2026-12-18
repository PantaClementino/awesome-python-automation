#!/usr/bin/env python3
"""
CSV Data Cleaner - Clean and preprocess CSV data
Part of Awesome Python Automation
"""

import pandas as pd
import numpy as np
from pathlib import Path

class CSV Cleaner:
    """Clean and preprocess CSV data with common operations."""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.df = None
        self.original_shape = None
        
    def load(self):
        """Load CSV file into pandas DataFrame."""
        self.df = pd.read_csv(self.file_path)
        self.original_shape = self.df.shape
        print(f"Loaded {self.file_path}")
        print(f"Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        return self.df
    
    def remove_duplicates(self, subset=None):
        """Remove duplicate rows."""
        if self.df is None:
            raise ValueError("Load data first with load()")
        
        before = len(self.df)
        self.df = self.df.drop_duplicates(subset=subset)
        after = len(self.df)
        removed = before - after
        print(f"Removed {removed} duplicate rows")
        return self.df
    
    def handle_missing_values(self, strategy='drop', fill_value=None):
        """Handle missing values in the dataset."""
        if self.df is None:
            raise ValueError("Load data first with load()")
        
        missing_before = self.df.isnull().sum().sum()
        
        if strategy == 'drop':
            self.df = self.df.dropna()
        elif strategy == 'fill':
            if fill_value is None:
                raise ValueError("fill_value required for 'fill' strategy")
            self.df = self.df.fillna(fill_value)
        elif strategy == 'mean':
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                self.df[col] = self.df[col].fillna(self.df[col].mean())
        elif strategy == 'median':
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                self.df[col] = self.df[col].fillna(self.df[col].median())
        elif strategy == 'mode':
            for col in self.df.columns:
                self.df[col] = self.df[col].fillna(self.df[col].mode()[0])
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
        
        missing_after = self.df.isnull().sum().sum()
        print(f"Handled {missing_before - missing_after} missing values")
        return self.df
    
    def clean_column_names(self):
        """Clean column names: lowercase, replace spaces with underscores."""
        if self.df is None:
            raise ValueError("Load data first with load()")
        
        self.df.columns = (
            self.df.columns
            .str.lower()
            .str.replace(' ', '_')
            .str.replace(r'[^\w]', '', regex=True)
        )
        print("Cleaned column names")
        return self.df
    
    def convert_dates(self, columns, date_format=None):
        """Convert columns to datetime."""
        if self.df is None:
            raise ValueError("Load data first with load()")
        
        for col in columns:
            if col in self.df.columns:
                self.df[col] = pd.to_datetime(self.df[col], format=date_format, errors='coerce')
                print(f"Converted {col} to datetime")
        
        return self.df
    
    def remove_outliers(self, columns, method='iqr', threshold=1.5):
        """Remove outliers from numeric columns."""
        if self.df is None:
            raise ValueError("Load data first with load()")
        
        before = len(self.df)
        
        for col in columns:
            if col not in self.df.columns:
                continue
                
            if method == 'iqr':
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower = Q1 - threshold * IQR
                upper = Q3 + threshold * IQR
                self.df = self.df[(self.df[col] >= lower) & (self.df[col] <= upper)]
            elif method == 'zscore':
                mean = self.df[col].mean()
                std = self.df[col].std()
                z_scores = np.abs((self.df[col] - mean) / std)
                self.df = self.df[z_scores < threshold]
        
        after = len(self.df)
        print(f"Removed {before - after} outliers")
        return self.df
    
    def save(self, output_path):
        """Save cleaned data to CSV."""
        if self.df is None:
            raise ValueError("No data to save")
        
        self.df.to_csv(output_path, index=False)
        print(f"\nSaved cleaned data to {output_path}")
        print(f"Original shape: {self.original_shape}")
        print(f"Final shape: {self.df.shape}")
        return self.df

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python csv_cleaner.py <input.csv> <output.csv> [--strategy drop|fill|mean|median|mode]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    strategy = 'drop'
    if '--strategy' in sys.argv:
        idx = sys.argv.index('--strategy')
        if idx + 1 < len(sys.argv):
            strategy = sys.argv[idx + 1]
    
    cleaner = CSV Cleaner(input_file)
    cleaner.load()
    cleaner.remove_duplicates()
    cleaner.handle_missing_values(strategy=strategy)
    cleaner.clean_column_names()
    cleaner.save(output_file)
