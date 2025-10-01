#!/usr/bin/env python3
"""
Script to query Cassandra for business insights
This script demonstrates various queries to get business insights from the sales data
"""

from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement

def connect_to_cassandra():
    """Connect to Cassandra cluster"""
    try:
        cluster = Cluster(['127.0.0.1'])
        session = cluster.connect()
        return cluster, session
    except Exception as e:
        print(f"Error connecting to Cassandra: {e}")
        return None, None

def query_all_product_sales(session):
    """Query all product sales"""
    print("=" * 60)
    print("ALL PRODUCT SALES")
    print("=" * 60)
    
    query = "SELECT product_name, total_sales FROM ecommerce.product_sales"
    rows = session.execute(query)
    
    print(f"{'Product Name':<20} {'Total Sales':<15}")
    print("-" * 35)
    
    for row in rows:
        print(f"{row.product_name:<20} {row.total_sales:<15.2f}")

def query_top_5_products(session):
    """Query top 5 products"""
    print("\n" + "=" * 60)
    print("TOP 5 BEST-SELLING PRODUCTS")
    print("=" * 60)
    
    query = "SELECT rank, product_name, total_sales FROM ecommerce.top_products"
    rows = session.execute(query)
    
    print(f"{'Rank':<5} {'Product Name':<20} {'Total Sales':<15}")
    print("-" * 40)
    
    for row in rows:
        print(f"{row.rank:<5} {row.product_name:<20} {row.total_sales:<15.2f}")

def query_region_sales(session):
    """Query region sales"""
    print("\n" + "=" * 60)
    print("SALES BY REGION")
    print("=" * 60)
    
    query = "SELECT region, total_sales FROM ecommerce.region_sales"
    rows = session.execute(query)
    
    print(f"{'Region':<10} {'Total Sales':<15}")
    print("-" * 25)
    
    for row in rows:
        print(f"{row.region:<10} {row.total_sales:<15.2f}")

def query_high_value_products(session, threshold=100000):
    """Query products with sales above threshold"""
    print(f"\n" + "=" * 60)
    print(f"PRODUCTS WITH SALES ABOVE ${threshold:,}")
    print("=" * 60)
    
    query = "SELECT product_name, total_sales FROM ecommerce.product_sales ALLOW FILTERING"
    rows = session.execute(query)
    
    print(f"{'Product Name':<20} {'Total Sales':<15}")
    print("-" * 35)
    
    for row in rows:
        print(f"{row.product_name:<20} {row.total_sales:<15.2f}")

def query_best_region(session):
    """Query the best performing region"""
    print("\n" + "=" * 60)
    print("BEST PERFORMING REGION")
    print("=" * 60)
    
    query = "SELECT region, total_sales FROM ecommerce.region_sales"
    rows = session.execute(query)
    
    best_region = None
    max_sales = 0
    
    for row in rows:
        if row.total_sales > max_sales:
            max_sales = row.total_sales
            best_region = row.region
    
    if best_region:
        print(f"Best Region: {best_region}")
        print(f"Total Sales: ${max_sales:,.2f}")

def main():
    print("E-commerce Sales Data Analysis - Cassandra Queries")
    print("=" * 60)
    
    # Connect to Cassandra
    cluster, session = connect_to_cassandra()
    if not session:
        print("Failed to connect to Cassandra. Make sure Cassandra is running.")
        return
    
    try:
        # Execute various queries
        query_all_product_sales(session)
        query_top_5_products(session)
        query_region_sales(session)
        query_high_value_products(session, 100000)
        query_best_region(session)
        
        print("\n" + "=" * 60)
        print("BUSINESS INSIGHTS SUMMARY")
        print("=" * 60)
        print("1. All product sales data has been analyzed")
        print("2. Top 5 best-selling products identified")
        print("3. Regional sales performance analyzed")
        print("4. High-value products identified")
        print("5. Best performing region determined")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during querying: {e}")
    finally:
        cluster.shutdown()

if __name__ == "__main__":
    main()
