#!/usr/bin/env python3
"""
Simplified script to insert processed results into Cassandra
"""

import os
from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider

def connect_to_cassandra():
    """Connect to Cassandra cluster"""
    try:
        cluster = Cluster(['127.0.0.1'])
        session = cluster.connect()
        return cluster, session
    except Exception as e:
        print(f"Error connecting to Cassandra: {e}")
        return None, None

def read_output_file(filename):
    """Read processed output file"""
    try:
        with open(f'output/{filename}', 'r') as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"File output/{filename} not found!")
        return []

def insert_product_sales(session, product_sales_data):
    """Insert product sales data into Cassandra"""
    insert_query = """
    INSERT INTO ecommerce.product_sales (product_name, total_sales) 
    VALUES (?, ?)
    """
    
    prepared = session.prepare(insert_query)
    
    for line in product_sales_data:
        if line.strip():
            try:
                product_name, total_sales = line.strip().split('\t')
                total_sales = float(total_sales)
                session.execute(prepared, (product_name, total_sales))
                print(f"✓ Inserted: {product_name} -> ${total_sales:,.2f}")
            except ValueError as e:
                print(f"Error parsing line: {line.strip()} - {e}")
                continue

def insert_region_sales(session, region_sales_data):
    """Insert region sales data into Cassandra"""
    insert_query = """
    INSERT INTO ecommerce.region_sales (region, total_sales) 
    VALUES (?, ?)
    """
    
    prepared = session.prepare(insert_query)
    
    for line in region_sales_data:
        if line.strip():
            try:
                region, total_sales = line.strip().split('\t')
                total_sales = float(total_sales)
                session.execute(prepared, (region, total_sales))
                print(f"✓ Inserted: {region} -> ${total_sales:,.2f}")
            except ValueError as e:
                print(f"Error parsing line: {line.strip()} - {e}")
                continue

def insert_top_products(session, top_products_data):
    """Insert top 5 products into Cassandra"""
    insert_query = """
    INSERT INTO ecommerce.top_products (rank, product_name, total_sales) 
    VALUES (?, ?, ?)
    """
    
    prepared = session.prepare(insert_query)
    
    for line in top_products_data:
        if line.strip():
            try:
                rank, product_name, total_sales = line.strip().split('\t')
                rank = int(rank)
                total_sales = float(total_sales)
                session.execute(prepared, (rank, product_name, total_sales))
                print(f"✓ Inserted Top {rank}: {product_name} -> ${total_sales:,.2f}")
            except ValueError as e:
                print(f"Error parsing line: {line.strip()} - {e}")
                continue

def main():
    print("Inserting processed data into Cassandra...")
    print("=" * 50)
    
    # Connect to Cassandra
    cluster, session = connect_to_cassandra()
    if not session:
        print("Failed to connect to Cassandra. Make sure Cassandra is running.")
        return False
    
    try:
        # Read processed data
        print("Reading processed data files...")
        product_sales_data = read_output_file('product_sales.txt')
        region_sales_data = read_output_file('region_sales.txt')
        top_products_data = read_output_file('top_products.txt')
        
        if not product_sales_data or not region_sales_data or not top_products_data:
            print("No processed data found. Run process_data_python.py first.")
            return False
        
        # Insert data into Cassandra
        print("\nInserting product sales data...")
        insert_product_sales(session, product_sales_data)
        
        print("\nInserting region sales data...")
        insert_region_sales(session, region_sales_data)
        
        print("\nInserting top 5 products...")
        insert_top_products(session, top_products_data)
        
        print("\n" + "=" * 50)
        print("🎉 Data insertion completed successfully!")
        print("=" * 50)
        return True
        
    except Exception as e:
        print(f"Error during data insertion: {e}")
        return False
    finally:
        cluster.shutdown()

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Data insertion failed!")
