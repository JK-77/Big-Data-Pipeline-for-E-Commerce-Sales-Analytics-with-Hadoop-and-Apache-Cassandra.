#!/bin/bash

# Script to run MapReduce jobs for E-commerce Sales Data Analysis
# Make sure Hadoop is running before executing this script

echo "Starting E-commerce Sales Data Analysis with Hadoop MapReduce..."

# Set Hadoop streaming jar path (adjust if needed)
HADOOP_STREAMING_JAR="/opt/homebrew/Cellar/hadoop/3.3.6/libexec/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar"

# Check if Hadoop is running
if ! jps | grep -q "NameNode"; then
    echo "Error: Hadoop is not running. Please start Hadoop first."
    echo "Run: start-dfs.sh && start-yarn.sh"
    exit 1
fi

# Create input directory in HDFS
echo "Creating input directory in HDFS..."
hdfs dfs -mkdir -p /user/project/input

# Upload sales data to HDFS
echo "Uploading sales_data.csv to HDFS..."
hdfs dfs -put sales_data.csv /user/project/input/

# Remove output directories if they exist
echo "Cleaning up previous output directories..."
hdfs dfs -rm -r -f /user/project/output/product_sales
hdfs dfs -rm -r -f /user/project/output/region_sales

# Run Product Sales MapReduce Job
echo "Running Product Sales MapReduce Job..."
hadoop jar $HADOOP_STREAMING_JAR \
    -files ProductSalesMapper.py,ProductSalesReducer.py \
    -mapper ProductSalesMapper.py \
    -reducer ProductSalesReducer.py \
    -input /user/project/input/sales_data.csv \
    -output /user/project/output/product_sales

# Run Region Sales MapReduce Job
echo "Running Region Sales MapReduce Job..."
hadoop jar $HADOOP_STREAMING_JAR \
    -files RegionSalesMapper.py,RegionSalesReducer.py \
    -mapper RegionSalesMapper.py \
    -reducer RegionSalesReducer.py \
    -input /user/project/input/sales_data.csv \
    -output /user/project/output/region_sales

# Display results
echo "Product Sales Results:"
hdfs dfs -cat /user/project/output/product_sales/part-00000

echo ""
echo "Region Sales Results:"
hdfs dfs -cat /user/project/output/region_sales/part-00000

echo ""
echo "MapReduce jobs completed successfully!"
echo "Results are stored in HDFS at:"
echo "  - Product Sales: /user/project/output/product_sales/"
echo "  - Region Sales: /user/project/output/region_sales/"
