#!/usr/bin/env python3
"""
Region Sales Reducer for Hadoop MapReduce
Aggregates total sales per region
"""

import sys

def main():
    current_region = None
    total_sales = 0.0
    
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
            
        try:
            region, sales = line.split('\t')
            sales = float(sales)
            
            if current_region == region:
                total_sales += sales
            else:
                if current_region is not None:
                    # Output previous region's total
                    print(f"{current_region}\t{total_sales}")
                
                # Start new region
                current_region = region
                total_sales = sales
                
        except ValueError:
            # Skip malformed lines
            continue
    
    # Output last region
    if current_region is not None:
        print(f"{current_region}\t{total_sales}")

if __name__ == "__main__":
    main()
