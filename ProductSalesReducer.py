#!/usr/bin/env python3
"""
Product Sales Reducer for Hadoop MapReduce
Aggregates total sales per product
"""

import sys

def main():
    current_product = None
    total_sales = 0.0
    
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
            
        try:
            product_name, sales = line.split('\t')
            sales = float(sales)
            
            if current_product == product_name:
                total_sales += sales
            else:
                if current_product is not None:
                    # Output previous product's total
                    print(f"{current_product}\t{total_sales}")
                
                # Start new product
                current_product = product_name
                total_sales = sales
                
        except ValueError:
            # Skip malformed lines
            continue
    
    # Output last product
    if current_product is not None:
        print(f"{current_product}\t{total_sales}")

if __name__ == "__main__":
    main()
