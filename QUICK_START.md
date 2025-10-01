# 🚀 Quick Start Guide

## One-Command Setup and Execution

To run the entire E-commerce Sales Data Analysis project with a single command:

```bash
./run_complete_project.sh
```

This script will automatically:
1. ✅ Start Hadoop services (HDFS + YARN)
2. ✅ Start Cassandra database
3. ✅ Run MapReduce jobs to process sales data
4. ✅ Create Cassandra schema
5. ✅ Insert processed data into Cassandra
6. ✅ Query Cassandra for business insights
7. ✅ Display comprehensive results

## Manual Step-by-Step Execution

If you prefer to run each step manually:

### 1. Install Dependencies
```bash
./install_dependencies.sh
./setup_hadoop.sh
./setup_cassandra.sh
```

### 2. Start Services
```bash
# Start Hadoop
start-dfs.sh
start-yarn.sh

# Start Cassandra (in new terminal)
cassandra -f
```

### 3. Run MapReduce Jobs
```bash
./run_mapreduce_jobs.sh
```

### 4. Setup Cassandra Schema
```bash
cqlsh -f cassandra_schema.cql
```

### 5. Insert Data into Cassandra
```bash
python3 insert_to_cassandra.py
```

### 6. Query for Business Insights
```bash
python3 query_cassandra.py
```

## Expected Results

After successful execution, you'll see:

- **Product Sales Analysis**: Total sales per product
- **Top 5 Products**: Best-selling products ranked
- **Regional Analysis**: Sales performance by region
- **Business Insights**: Key findings and recommendations

## Troubleshooting

### If Hadoop fails to start:
```bash
stop-dfs.sh && stop-yarn.sh
hdfs namenode -format -force
start-dfs.sh && start-yarn.sh
```

### If Cassandra fails to start:
```bash
pkill -f cassandra
cassandra -f
```

### If Python dependencies are missing:
```bash
pip3 install cassandra-driver pandas numpy
```

## Stop Services

When done, stop the services:
```bash
# Stop Hadoop
stop-dfs.sh && stop-yarn.sh

# Stop Cassandra
pkill -f cassandra
```

---

**Ready to analyze your e-commerce data? Run `./run_complete_project.sh` and watch the magic happen! 🎉**
