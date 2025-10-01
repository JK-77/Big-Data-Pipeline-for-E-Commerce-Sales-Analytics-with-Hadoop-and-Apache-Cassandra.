#!/usr/bin/env python3
"""
Product Sales Mapper for Hadoop MapReduce
Calculates total sales per product
"""

import sys

def main():
    for line in sys.stdin:
        # Skip header line
        if line.startswith('order_id'):
            continue
            
        # Parse CSV line
        try:
            parts = line.strip().split(',')
            if len(parts) >= 6:
                order_id = parts[0]
                product_name = parts[1]
                category = parts[2]
                quantity = int(parts[3])
                price = float(parts[4])
                region = parts[5]
                
                # Calculate total sales for this line
                total_sales = quantity * price
                
                # Output: product_name \t total_sales
                print(f"{product_name}\t{total_sales}")
                
        except (ValueError, IndexError) as e:
            # Skip malformed lines
            continue

if __name__ == "__main__":
    main()
