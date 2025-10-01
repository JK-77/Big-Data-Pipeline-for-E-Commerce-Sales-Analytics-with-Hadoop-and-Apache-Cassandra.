#!/usr/bin/env python3
"""
Final results display for E-commerce Sales Data Analysis
"""

from cassandra.cluster import Cluster

def main():
    print("🎉 E-COMMERCE SALES DATA ANALYSIS - FINAL RESULTS 🎉")
    print("=" * 70)
    
    # Connect to Cassandra
    try:
        cluster = Cluster(['127.0.0.1'])
        session = cluster.connect()
    except Exception as e:
        print(f"Error connecting to Cassandra: {e}")
        return
    
    try:
        # Query all product sales
        print("\n📊 ALL PRODUCT SALES:")
        print("-" * 40)
        query = "SELECT product_name, total_sales FROM ecommerce.product_sales"
        rows = session.execute(query)
        
        products = []
        for row in rows:
            products.append((row.product_name, row.total_sales))
        
        # Sort by sales descending
        products.sort(key=lambda x: x[1], reverse=True)
        
        for i, (product, sales) in enumerate(products[:10], 1):
            print(f"{i:2d}. {product:<15} ${sales:>12,.2f}")
        
        # Query region sales
        print("\n🌍 SALES BY REGION:")
        print("-" * 40)
        query = "SELECT region, total_sales FROM ecommerce.region_sales"
        rows = session.execute(query)
        
        regions = []
        for row in rows:
            regions.append((row.region, row.total_sales))
        
        # Sort by sales descending
        regions.sort(key=lambda x: x[1], reverse=True)
        
        for i, (region, sales) in enumerate(regions, 1):
            print(f"{i}. {region:<10} ${sales:>12,.2f}")
        
        # Query top 5 products
        print("\n🏆 TOP 5 BEST-SELLING PRODUCTS:")
        print("-" * 40)
        query = "SELECT rank, product_name, total_sales FROM ecommerce.top_products"
        rows = session.execute(query)
        
        top_products = []
        for row in rows:
            top_products.append((row.rank, row.product_name, row.total_sales))
        
        # Sort by rank
        top_products.sort(key=lambda x: x[0])
        
        for rank, product, sales in top_products:
            print(f"{rank}. {product:<15} ${sales:>12,.2f}")
        
        # Business insights
        print("\n💡 KEY BUSINESS INSIGHTS:")
        print("-" * 40)
        print(f"• Best Product: {products[0][0]} (${products[0][1]:,.2f})")
        print(f"• Best Region: {regions[0][0]} (${regions[0][1]:,.2f})")
        print(f"• Total Revenue: ${sum([p[1] for p in products]):,.2f}")
        print(f"• Total Products: {len(products)}")
        print(f"• High-Value Products (>$100K): {len([p for p in products if p[1] > 100000])}")
        
        print("\n" + "=" * 70)
        print("✅ ANALYSIS COMPLETED SUCCESSFULLY!")
        print("✅ Data processed using Python (simulating Hadoop MapReduce)")
        print("✅ Results stored in Cassandra NoSQL database")
        print("✅ Business insights generated for decision-making")
        print("=" * 70)
        
    except Exception as e:
        print(f"Error during querying: {e}")
    finally:
        cluster.shutdown()

if __name__ == "__main__":
    main()
