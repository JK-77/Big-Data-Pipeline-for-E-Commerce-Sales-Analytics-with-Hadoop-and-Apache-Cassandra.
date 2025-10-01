#!/usr/bin/env python3
"""
Script to insert MapReduce results into Cassandra
This script reads the output from Hadoop MapReduce jobs and inserts them into Cassandra
"""

import subprocess
import sys
from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider

def get_hdfs_output(file_path):
    """Get output from HDFS file"""
    try:
        result = subprocess.run(['hdfs', 'dfs', '-cat', file_path], 
                              capture_output=True, text=True, check=True)
        return result.stdout.strip().split('\n')
    except subprocess.CalledProcessError as e:
        print(f"Error reading from HDFS: {e}")
        return []

def connect_to_cassandra():
    """Connect to Cassandra cluster"""
    try:
        cluster = Cluster(['127.0.0.1'])
        session = cluster.connect()
        return cluster, session
    except Exception as e:
        print(f"Error connecting to Cassandra: {e}")
        return None, None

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
                product_name, total_sales = line.split('\t')
                total_sales = float(total_sales)
                session.execute(prepared, (product_name, total_sales))
                print(f"Inserted: {product_name} -> {total_sales}")
            except ValueError as e:
                print(f"Error parsing line: {line} - {e}")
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
                region, total_sales = line.split('\t')
                total_sales = float(total_sales)
                session.execute(prepared, (region, total_sales))
                print(f"Inserted: {region} -> {total_sales}")
            except ValueError as e:
                print(f"Error parsing line: {line} - {e}")
                continue

def insert_top_products(session, product_sales_data):
    """Insert top 5 products into Cassandra"""
    # Sort products by sales and get top 5
    products = []
    for line in product_sales_data:
        if line.strip():
            try:
                product_name, total_sales = line.split('\t')
                total_sales = float(total_sales)
                products.append((product_name, total_sales))
            except ValueError:
                continue
    
    # Sort by sales (descending) and take top 5
    products.sort(key=lambda x: x[1], reverse=True)
    top_5 = products[:5]
    
    insert_query = """
    INSERT INTO ecommerce.top_products (rank, product_name, total_sales) 
    VALUES (?, ?, ?)
    """
    
    prepared = session.prepare(insert_query)
    
    for rank, (product_name, total_sales) in enumerate(top_5, 1):
        session.execute(prepared, (rank, product_name, total_sales))
        print(f"Inserted Top {rank}: {product_name} -> {total_sales}")

def main():
    print("Starting Cassandra data insertion...")
    
    # Connect to Cassandra
    cluster, session = connect_to_cassandra()
    if not session:
        print("Failed to connect to Cassandra. Make sure Cassandra is running.")
        sys.exit(1)
    
    try:
        # Read product sales data from HDFS
        print("Reading product sales data from HDFS...")
        product_sales_data = get_hdfs_output('/user/project/output/product_sales/part-00000')
        
        # Read region sales data from HDFS
        print("Reading region sales data from HDFS...")
        region_sales_data = get_hdfs_output('/user/project/output/region_sales/part-00000')
        
        if not product_sales_data or not region_sales_data:
            print("No data found in HDFS. Make sure MapReduce jobs have completed successfully.")
            sys.exit(1)
        
        # Insert data into Cassandra
        print("Inserting product sales data...")
        insert_product_sales(session, product_sales_data)
        
        print("Inserting region sales data...")
        insert_region_sales(session, region_sales_data)
        
        print("Inserting top 5 products...")
        insert_top_products(session, product_sales_data)
        
        print("Data insertion completed successfully!")
        
    except Exception as e:
        print(f"Error during data insertion: {e}")
    finally:
        cluster.shutdown()

if __name__ == "__main__":
    main()
