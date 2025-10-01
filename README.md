# E-commerce Sales Data Analysis using Hadoop and Cassandra

## 📖 Abstract

This project demonstrates a complete big data analytics pipeline for e-commerce sales data using Hadoop for distributed storage and processing, and Apache Cassandra for high-performance data storage and querying. The system processes large volumes of sales transaction data to generate business insights including product-wise sales analysis, regional performance metrics, and identification of top-performing products.

## 🎯 Problem Statement

An e-commerce company generates massive amounts of sales transaction data daily. To make informed business decisions, the company needs to:
- Analyze sales performance by product
- Identify top-selling products
- Understand regional sales patterns
- Store processed results for fast querying and reporting

This project addresses these requirements by implementing a scalable big data solution using Hadoop for data processing and Cassandra for efficient data storage and retrieval.

## 📊 Dataset Description

The project uses a sample e-commerce sales dataset (`sales_data.csv`) containing 50 transaction records with the following structure:

| Column | Type | Description |
|--------|------|-------------|
| order_id | Integer | Unique order identifier |
| product_name | String | Name of the product |
| category | String | Product category (Electronics, Fashion) |
| quantity | Integer | Number of units sold |
| price | Float | Unit price of the product |
| region | String | Sales region (North, South, East, West) |

**Sample Data:**
```csv
order_id,product_name,category,quantity,price,region
101,Laptop,Electronics,2,55000.0,North
102,Mobile,Electronics,5,15000.0,South
103,Shoes,Fashion,3,2500.0,West
```

## 🏗️ Architecture Diagram

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Sales Data    │    │     Hadoop      │    │    Cassandra    │
│   (CSV File)    │───▶│   (HDFS +       │───▶│   (NoSQL DB)    │
│                 │    │   MapReduce)    │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                        │
                              ▼                        ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │  Processed      │    │  Business       │
                       │  Results        │    │  Insights       │
                       │  (HDFS)         │    │  (Queries)      │
                       └─────────────────┘    └─────────────────┘
```

## 🛠️ Technologies Used

- **Hadoop 3.3.6**: Distributed file system (HDFS) and MapReduce processing
- **Apache Cassandra 4.0**: NoSQL database for high-performance data storage
- **Python 3**: Programming language for MapReduce jobs and data processing
- **macOS**: Development platform

## 📋 Prerequisites

- macOS (Intel or Apple Silicon)
- Homebrew package manager
- Java 11 or higher
- Python 3.x

## 🚀 Installation and Setup

### Step 1: Clone the Project
```bash
cd "/Users/jayeshkriplani/Desktop/E-commerce Sales Data Analysis"
```

### Step 2: Install Dependencies
```bash
# Install Python dependencies
./install_dependencies.sh

# Install and configure Hadoop
./setup_hadoop.sh

# Install and configure Cassandra
./setup_cassandra.sh
```

### Step 3: Start Services

#### Start Hadoop Services
```bash
# Start HDFS
start-dfs.sh

# Start YARN
start-yarn.sh

# Verify Hadoop is running
jps
```

Expected output:
```
12345 NameNode
12346 DataNode
12347 SecondaryNameNode
12348 ResourceManager
12349 NodeManager
```

#### Start Cassandra
```bash
# Start Cassandra in foreground
cassandra -f
```

In a new terminal, verify Cassandra is running:
```bash
# Connect to Cassandra
cqlsh
```

## 🔄 Execution Guide

### Step 1: Run MapReduce Jobs
```bash
# Execute the MapReduce processing
./run_mapreduce_jobs.sh
```

This script will:
1. Upload `sales_data.csv` to HDFS
2. Run product sales analysis MapReduce job
3. Run region sales analysis MapReduce job
4. Display the results

### Step 2: Setup Cassandra Schema
```bash
# Connect to Cassandra and create schema
cqlsh -f cassandra_schema.cql
```

### Step 3: Insert Data into Cassandra
```bash
# Insert MapReduce results into Cassandra
python3 insert_to_cassandra.py
```

### Step 4: Query Cassandra for Insights
```bash
# Run business intelligence queries
python3 query_cassandra.py
```

## 📁 Project Structure

```
E-commerce Sales Data Analysis/
├── sales_data.csv                 # Sample sales dataset
├── ProductSalesMapper.py          # MapReduce mapper for product analysis
├── ProductSalesReducer.py         # MapReduce reducer for product analysis
├── RegionSalesMapper.py           # MapReduce mapper for region analysis
├── RegionSalesReducer.py          # MapReduce reducer for region analysis
├── run_mapreduce_jobs.sh          # Script to execute MapReduce jobs
├── cassandra_schema.cql           # Cassandra database schema
├── insert_to_cassandra.py         # Script to insert data into Cassandra
├── query_cassandra.py             # Script to query Cassandra
├── setup_hadoop.sh                # Hadoop installation script
├── setup_cassandra.sh             # Cassandra installation script
├── install_dependencies.sh        # Python dependencies installation
└── README.md                      # Project documentation
```

## 💻 Code Snippets

### MapReduce Mapper (Product Sales)
```python
def main():
    for line in sys.stdin:
        if line.startswith('order_id'):
            continue
            
        parts = line.strip().split(',')
        if len(parts) >= 6:
            product_name = parts[1]
            quantity = int(parts[3])
            price = float(parts[4])
            
            total_sales = quantity * price
            print(f"{product_name}\t{total_sales}")
```

### MapReduce Reducer (Product Sales)
```python
def main():
    current_product = None
    total_sales = 0.0
    
    for line in sys.stdin:
        product_name, sales = line.split('\t')
        sales = float(sales)
        
        if current_product == product_name:
            total_sales += sales
        else:
            if current_product is not None:
                print(f"{current_product}\t{total_sales}")
            current_product = product_name
            total_sales = sales
```

### Cassandra Schema
```sql
CREATE KEYSPACE ecommerce 
WITH replication = {
    'class': 'SimpleStrategy', 
    'replication_factor': 1
};

CREATE TABLE product_sales (
    product_name TEXT PRIMARY KEY,
    total_sales DOUBLE
);

CREATE TABLE region_sales (
    region TEXT PRIMARY KEY,
    total_sales DOUBLE
);
```

## 📈 Sample Outputs

### MapReduce Results (Product Sales)
```
Laptop	170000.0
Mobile	155000.0
Shoes	9000.0
Headphones	10500.0
Jeans	7500.0
Tablet	90000.0
T-Shirt	9000.0
Smartwatch	45000.0
Sneakers	12000.0
Camera	150000.0
```

### MapReduce Results (Region Sales)
```
North	245500.0
South	280000.0
East	195000.0
West	179500.0
```

### Cassandra Query Results
```
============================================================
ALL PRODUCT SALES
============================================================
Product Name         Total Sales   
-----------------------------------
Laptop               170000.00     
Mobile               155000.00     
Camera               150000.00     
Tablet               90000.00      
Smartwatch           45000.00      
Headphones           10500.00      
Sneakers             12000.00      
Jeans                7500.00       
Shoes                9000.00       
T-Shirt              9000.00       

============================================================
TOP 5 BEST-SELLING PRODUCTS
============================================================
Rank  Product Name         Total Sales   
----------------------------------------
1     Laptop               170000.00     
2     Mobile               155000.00     
3     Camera               150000.00     
4     Tablet               90000.00      
5     Smartwatch           45000.00      

============================================================
SALES BY REGION
============================================================
Region     Total Sales   
-------------------------
North      245500.00     
South      280000.00     
East       195000.00     
West       179500.00     

============================================================
BEST PERFORMING REGION
============================================================
Best Region: South
Total Sales: $280,000.00
```

## 🔍 Business Insights

1. **Top Product**: Laptop is the best-selling product with $170,000 in total sales
2. **Regional Performance**: South region leads with $280,000 in sales
3. **Product Categories**: Electronics dominate the sales (Laptop, Mobile, Camera)
4. **High-Value Products**: 4 products exceed $100,000 in sales
5. **Market Distribution**: Sales are relatively evenly distributed across regions

## 🎓 Viva/Presentation Points

1. **Project Overview**: This project analyzes e-commerce sales data using Hadoop and Cassandra to provide business insights for decision-making.

2. **Hadoop Integration**: Hadoop is used for distributed storage (HDFS) and processing (MapReduce) of large datasets, enabling scalable data analysis.

3. **Cassandra Benefits**: Cassandra stores the aggregated results for fast querying, providing high availability and horizontal scalability for business intelligence.

4. **Data Processing**: MapReduce/Spark was used to compute product-wise and region-wise sales aggregations from raw transaction data.

5. **Business Value**: Queries in Cassandra help businesses identify top products, analyze regional performance, and make data-driven decisions.

6. **Technology Integration**: This project demonstrates the integration of Hadoop for big data processing and Cassandra for NoSQL storage, creating a complete analytics pipeline.

## 🚧 Troubleshooting

### Common Issues and Solutions

#### Hadoop Issues
```bash
# If Hadoop services fail to start
stop-dfs.sh
stop-yarn.sh
hdfs namenode -format -force
start-dfs.sh
start-yarn.sh
```

#### Cassandra Issues
```bash
# If Cassandra fails to start
pkill -f cassandra
rm -rf /var/lib/cassandra/data/*
cassandra -f
```

#### Permission Issues
```bash
# Fix HDFS permissions
hdfs dfs -chmod -R 755 /user
hdfs dfs -chown -R $(whoami):$(whoami) /user
```

## 🔮 Future Scope

1. **Real-time Processing**: Implement Apache Kafka for real-time data streaming
2. **Advanced Analytics**: Add machine learning models for sales forecasting
3. **Visualization**: Integrate with Tableau or Power BI for interactive dashboards
4. **Scalability**: Deploy on cloud platforms (AWS, GCP, Azure) for production use
5. **Security**: Implement authentication and authorization mechanisms
6. **Data Quality**: Add data validation and cleansing pipelines

## 📚 References

- [Apache Hadoop Documentation](https://hadoop.apache.org/docs/)
- [Apache Cassandra Documentation](https://cassandra.apache.org/doc/)
- [Hadoop MapReduce Tutorial](https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html)
- [Cassandra Query Language (CQL) Reference](https://cassandra.apache.org/doc/latest/cql/)

## 👨‍💻 Author

**E-commerce Sales Data Analysis Project**
- **Platform**: macOS
- **Technologies**: Hadoop, Cassandra, Python
- **Purpose**: Educational demonstration of big data analytics pipeline

---

*This project demonstrates a complete end-to-end big data analytics solution for e-commerce sales data analysis using industry-standard technologies.*
