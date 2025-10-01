#!/usr/bin/env python3
"""
Python-based data processing for E-commerce Sales Data Analysis
This simulates the MapReduce functionality using pure Python
"""

import pandas as pd
import os

def process_sales_data():
    """Process sales data and generate analytics results"""
    
    print("Processing E-commerce Sales Data...")
    print("=" * 50)
    
    # Read the sales data
    try:
        df = pd.read_csv('sales_data.csv')
        print(f"✓ Loaded {len(df)} sales records")
    except FileNotFoundError:
        print("✗ sales_data.csv not found!")
        return False
    
    # Calculate total sales per product
    print("\n1. Calculating product-wise sales...")
    df['total_sales'] = df['quantity'] * df['price']
    product_sales = df.groupby('product_name')['total_sales'].sum().reset_index()
    product_sales = product_sales.sort_values('total_sales', ascending=False)
    
    print("Product Sales Results:")
    print("-" * 30)
    for _, row in product_sales.iterrows():
        print(f"{row['product_name']:<15} {row['total_sales']:>12.2f}")
    
    # Calculate total sales per region
    print("\n2. Calculating region-wise sales...")
    region_sales = df.groupby('region')['total_sales'].sum().reset_index()
    region_sales = region_sales.sort_values('total_sales', ascending=False)
    
    print("Region Sales Results:")
    print("-" * 30)
    for _, row in region_sales.iterrows():
        print(f"{row['region']:<10} {row['total_sales']:>12.2f}")
    
    # Get top 5 products
    print("\n3. Top 5 Best-Selling Products:")
    print("-" * 40)
    top_5 = product_sales.head(5)
    for i, (_, row) in enumerate(top_5.iterrows(), 1):
        print(f"{i}. {row['product_name']:<15} ${row['total_sales']:>10,.2f}")
    
    # Save results to files for Cassandra insertion
    print("\n4. Saving processed results...")
    
    # Create output directory
    os.makedirs('output', exist_ok=True)
    
    # Save product sales
    with open('output/product_sales.txt', 'w') as f:
        for _, row in product_sales.iterrows():
            f.write(f"{row['product_name']}\t{row['total_sales']}\n")
    
    # Save region sales
    with open('output/region_sales.txt', 'w') as f:
        for _, row in region_sales.iterrows():
            f.write(f"{row['region']}\t{row['total_sales']}\n")
    
    # Save top 5 products
    with open('output/top_products.txt', 'w') as f:
        for i, (_, row) in enumerate(top_5.iterrows(), 1):
            f.write(f"{i}\t{row['product_name']}\t{row['total_sales']}\n")
    
    print("✓ Results saved to output/ directory")
    
    # Display summary
    print("\n5. Business Insights Summary:")
    print("-" * 40)
    print(f"Total Revenue: ${df['total_sales'].sum():,.2f}")
    print(f"Total Orders: {len(df)}")
    print(f"Best Product: {product_sales.iloc[0]['product_name']} (${product_sales.iloc[0]['total_sales']:,.2f})")
    print(f"Best Region: {region_sales.iloc[0]['region']} (${region_sales.iloc[0]['total_sales']:,.2f})")
    print(f"Average Order Value: ${df['total_sales'].mean():,.2f}")
    
    return True

if __name__ == "__main__":
    success = process_sales_data()
    if success:
        print("\n" + "=" * 50)
        print("🎉 Data processing completed successfully!")
        print("=" * 50)
    else:
        print("\n❌ Data processing failed!")
