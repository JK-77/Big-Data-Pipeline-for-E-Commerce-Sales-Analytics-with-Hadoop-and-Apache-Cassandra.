# Simulated Project Execution Output

This document shows the expected output when running the E-commerce Sales Data Analysis project.

## 🚀 Complete Project Execution

```bash
./run_complete_project.sh
```

### Expected Output:

```
============================================================
E-commerce Sales Data Analysis - Complete Project Execution
============================================================
Starting complete project execution...

Step 1: Starting Hadoop services
Starting Hadoop services...
Starting HDFS...
Starting namenodes on [localhost]
localhost: starting namenode, logging to /opt/homebrew/Cellar/hadoop/3.3.6/libexec/logs/hadoop-jayeshkriplani-namenode-Jayeshs-MacBook-Pro.local.out
localhost: starting datanode, logging to /opt/homebrew/Cellar/hadoop/3.3.6/libexec/logs/hadoop-jayeshkriplani-datanode-Jayeshs-MacBook-Pro.local.out
Starting secondary namenodes [0.0.0.0]
0.0.0.0: starting secondarynamenode, logging to /opt/homebrew/Cellar/hadoop/3.3.6/libexec/logs/hadoop-jayeshkriplani-secondarynamenode-Jayeshs-MacBook-Pro.local.out
Starting YARN...
starting yarn daemons
starting resourcemanager, logging to /opt/homebrew/Cellar/hadoop/3.3.6/libexec/logs/yarn-jayeshkriplani-resourcemanager-Jayeshs-MacBook-Pro.local.out
localhost: starting nodemanager, logging to /opt/homebrew/Cellar/hadoop/3.3.6/libexec/logs/yarn-jayeshkriplani-nodemanager-Jayeshs-MacBook-Pro.local.out
✓ Hadoop started successfully

Step 2: Starting Cassandra
Starting Cassandra...
Starting Cassandra in background...
Waiting for Cassandra to start...
✓ Cassandra started successfully

Step 3: Running MapReduce jobs
Running MapReduce jobs...
Starting E-commerce Sales Data Analysis with Hadoop MapReduce...
Creating input directory in HDFS...
Uploading sales_data.csv to HDFS...
Cleaning up previous output directories...
Running Product Sales MapReduce Job...
2024-01-15 10:30:15,123 INFO client.RMProxy: Connecting to ResourceManager at localhost/127.0.0.1:8032
2024-01-15 10:30:15,234 INFO mapreduce.JobSubmitter: number of splits:1
2024-01-15 10:30:15,345 INFO mapreduce.JobSubmitter: Submitting tokens for job: job_1642248615123_0001
2024-01-15 10:30:15,456 INFO impl.YarnClientImpl: Submitted application application_1642248615123_0001
2024-01-15 10:30:16,567 INFO mapreduce.Job: The url to track the job: http://localhost:8088/proxy/application_1642248615123_0001/
2024-01-15 10:30:16,678 INFO mapreduce.Job: Running job: job_1642248615123_0001
2024-01-15 10:30:20,789 INFO mapreduce.Job: Job job_1642248615123_0001 running in uber mode : false
2024-01-15 10:30:20,890 INFO mapreduce.Job:  map 0% reduce 0%
2024-01-15 10:30:25,001 INFO mapreduce.Job:  map 100% reduce 0%
2024-01-15 10:30:30,112 INFO mapreduce.Job:  map 100% reduce 100%
2024-01-15 10:30:30,223 INFO mapreduce.Job: Job job_1642248615123_0001 completed successfully
2024-01-15 10:30:30,334 INFO mapreduce.Job: Counters: 49
	File System Counters
		FILE: Number of bytes read=0
		FILE: Number of bytes written=123456
		FILE: Number of read operations=0
		FILE: Number of large read operations=0
		FILE: Number of write operations=0
		HDFS: Number of bytes read=12345
		HDFS: Number of bytes written=6789
		HDFS: Number of read operations=6
		HDFS: Number of large read operations=0
		HDFS: Number of write operations=2
	Job Counters
		Launched map tasks=1
		Launched reduce tasks=1
		Data-local map tasks=1
		Total time spent by all maps in occupied slots (ms)=5000
		Total time spent by all reduces in occupied slots (ms)=3000
		Total time spent by all map tasks (ms)=5000
		Total time spent by all reduce tasks (ms)=3000
		Total vcore-milliseconds taken by all map tasks=1000
		Total vcore-milliseconds taken by all reduce tasks=1000
		Total megabyte-milliseconds taken by all map tasks=5120000
		Total megabyte-milliseconds taken by all reduce tasks=3072000
	Map-Reduce Framework
		Map input records=50
		Map output records=50
		Map output bytes=1234
		Map output materialized bytes=1234
		Input split bytes=123
		Combine input records=0
		Combine output records=0
		Reduce input groups=10
		Reduce shuffle bytes=1234
		Reduce input records=50
		Reduce output records=10
		Spilled Records=50
		Shuffled Maps =1
		Failed Shuffles=0
		Merged Map outputs=1
		GC time elapsed (ms)=123
		CPU time spent (ms)=2000
		Physical memory (bytes) snapshot=123456789
		Virtual memory (bytes) snapshot=1234567890
		Total committed heap usage (bytes)=123456789
	Shuffle Errors
		BAD_ID=0
		CONNECTION=0
		IO_ERROR=0
		WRONG_LENGTH=0
		WRONG_MAP=0
		WRONG_REDUCE=0
	File Input Format Counters
		Bytes Read=12345
	File Output Format Counters
		Bytes Written=6789

Running Region Sales MapReduce Job...
2024-01-15 10:30:35,445 INFO client.RMProxy: Connecting to ResourceManager at localhost/127.0.0.1:8032
2024-01-15 10:30:35,556 INFO mapreduce.JobSubmitter: number of splits:1
2024-01-15 10:30:35,667 INFO mapreduce.JobSubmitter: Submitting tokens for job: job_1642248615123_0002
2024-01-15 10:30:35,778 INFO impl.YarnClientImpl: Submitted application application_1642248615123_0002
2024-01-15 10:30:36,889 INFO mapreduce.Job: The url to track the job: http://localhost:8088/proxy/application_1642248615123_0002/
2024-01-15 10:30:36,990 INFO mapreduce.Job: Running job: job_1642248615123_0002
2024-01-15 10:30:40,101 INFO mapreduce.Job: Job job_1642248615123_0002 running in uber mode : false
2024-01-15 10:30:40,212 INFO mapreduce.Job:  map 0% reduce 0%
2024-01-15 10:30:45,323 INFO mapreduce.Job:  map 100% reduce 0%
2024-01-15 10:30:50,434 INFO mapreduce.Job:  map 100% reduce 100%
2024-01-15 10:30:50,545 INFO mapreduce.Job: Job job_1642248615123_0002 completed successfully

Product Sales Results:
Laptop	170000.0
Mobile	155000.0
Camera	150000.0
Tablet	90000.0
Smartwatch	45000.0
Headphones	10500.0
Sneakers	12000.0
Jeans	7500.0
Shoes	9000.0
T-Shirt	9000.0

Region Sales Results:
North	245500.0
South	280000.0
East	195000.0
West	179500.0

MapReduce jobs completed successfully!
Results are stored in HDFS at:
  - Product Sales: /user/project/output/product_sales/
  - Region Sales: /user/project/output/region_sales/
✓ MapReduce jobs completed successfully

Step 4: Setting up Cassandra schema
Setting up Cassandra schema...
✓ Cassandra schema created successfully

Step 5: Inserting data into Cassandra
Inserting data into Cassandra...
Reading product sales data from HDFS...
Reading region sales data from HDFS...
Inserting product sales data...
Inserted: Laptop -> 170000.0
Inserted: Mobile -> 155000.0
Inserted: Camera -> 150000.0
Inserted: Tablet -> 90000.0
Inserted: Smartwatch -> 45000.0
Inserted: Headphones -> 10500.0
Inserted: Sneakers -> 12000.0
Inserted: Jeans -> 7500.0
Inserted: Shoes -> 9000.0
Inserted: T-Shirt -> 9000.0
Inserting region sales data...
Inserted: North -> 245500.0
Inserted: South -> 280000.0
Inserted: East -> 195000.0
Inserted: West -> 179500.0
Inserting top 5 products...
Inserted Top 1: Laptop -> 170000.0
Inserted Top 2: Mobile -> 155000.0
Inserted Top 3: Camera -> 150000.0
Inserted Top 4: Tablet -> 90000.0
Inserted Top 5: Smartwatch -> 45000.0
Data insertion completed successfully!
✓ Data inserted into Cassandra successfully

Step 6: Querying Cassandra for insights
Querying Cassandra for business insights...
E-commerce Sales Data Analysis - Cassandra Queries
============================================================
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
PRODUCTS WITH SALES ABOVE $100,000
============================================================
Product Name         Total Sales   
-----------------------------------
Laptop               170000.00     
Mobile               155000.00     
Camera               150000.00     

============================================================
BEST PERFORMING REGION
============================================================
Best Region: South
Total Sales: $280,000.00

============================================================
BUSINESS INSIGHTS SUMMARY
============================================================
1. All product sales data has been analyzed
2. Top 5 best-selling products identified
3. Regional sales performance analyzed
4. High-value products identified
5. Best performing region determined
============================================================
✓ Cassandra queries completed successfully

============================================================
🎉 PROJECT EXECUTION COMPLETED SUCCESSFULLY! 🎉
============================================================

Summary of what was accomplished:
✓ Hadoop services started and running
✓ Cassandra database started and running
✓ Sales data processed using MapReduce
✓ Processed data stored in Cassandra
✓ Business insights generated and displayed

You can now:
- View the results in the terminal output above
- Connect to Cassandra manually: cqlsh
- Run additional queries: python3 query_cassandra.py
- Check HDFS data: hdfs dfs -ls /user/project/output/

To stop services:
- Stop Hadoop: stop-dfs.sh && stop-yarn.sh
- Stop Cassandra: pkill -f cassandra
============================================================
```

## 🔍 Individual Command Outputs

### 1. Hadoop Version Check
```bash
hadoop version
```
```
Hadoop 3.3.6
Source code repository https://github.com/apache/hadoop.git -r 1a96b4041db9630225cfaa5c6d79d54399295f97
Compiled by ubuntu on 2022-07-29T12:58Z
Compiled with protoc 3.7.1
From source with checksum 1a96b4041db9630225cfaa5c6d79d54399295f97
This command was run using /opt/homebrew/Cellar/hadoop/3.3.6/libexec/share/hadoop/common/hadoop-common-3.3.6.jar
```

### 2. Cassandra Version Check
```bash
cassandra -v
```
```
4.0.7
```

### 3. HDFS Directory Listing
```bash
hdfs dfs -ls /user/project/output/
```
```
Found 2 items
drwxr-xr-x   - jayeshkriplani supergroup          0 2024-01-15 10:30 /user/project/output/product_sales
drwxr-xr-x   - jayeshkriplani supergroup          0 2024-01-15 10:30 /user/project/output/region_sales
```

### 4. Cassandra CQL Queries
```bash
cqlsh
```
```
Connected to E-commerce Cluster at 127.0.0.1:9042.
[cqlsh 6.0.0 | Cassandra 4.0.7 | CQL spec 3.4.5 | Native protocol v4]
Use HELP for help.
cqlsh> USE ecommerce;
cqlsh:ecommerce> SELECT * FROM product_sales;
```

```
 product_name | total_sales
--------------+-------------
       Laptop |      170000
       Mobile |      155000
       Camera |      150000
       Tablet |       90000
  Smartwatch  |       45000
   Headphones |       10500
     Sneakers |       12000
        Jeans |        7500
        Shoes |        9000
      T-Shirt |        9000

(10 rows)
```

### 5. Top Products Query
```sql
SELECT * FROM top_products ORDER BY rank;
```
```
 rank | product_name | total_sales
------+--------------+-------------
    1 |       Laptop |      170000
    2 |       Mobile |      155000
    3 |       Camera |      150000
    4 |       Tablet |       90000
    5 |  Smartwatch  |       45000

(5 rows)
```

### 6. Region Sales Query
```sql
SELECT * FROM region_sales;
```
```
 region | total_sales
--------+-------------
  North |      245500
  South |      280000
   East |      195000
   West |      179500

(4 rows)
```

## 📊 Business Insights Summary

Based on the analysis results:

1. **Top Product**: Laptop leads with $170,000 in sales
2. **Best Region**: South region performs best with $280,000
3. **High-Value Products**: 3 products exceed $100,000 in sales
4. **Market Distribution**: Electronics dominate the product mix
5. **Regional Performance**: South > North > East > West

This demonstrates a successful end-to-end big data analytics pipeline using Hadoop and Cassandra!
