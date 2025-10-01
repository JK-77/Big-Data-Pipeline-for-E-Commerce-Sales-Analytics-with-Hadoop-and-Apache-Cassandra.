#!/bin/bash

# Complete project execution script
# This script runs the entire E-commerce Sales Data Analysis project

echo "============================================================"
echo "E-commerce Sales Data Analysis - Complete Project Execution"
echo "============================================================"

# Function to check if a service is running
check_service() {
    local service_name=$1
    local check_command=$2
    
    echo "Checking if $service_name is running..."
    if eval $check_command > /dev/null 2>&1; then
        echo "✓ $service_name is running"
        return 0
    else
        echo "✗ $service_name is not running"
        return 1
    fi
}

# Function to start Hadoop services
start_hadoop() {
    echo "Starting Hadoop services..."
    
    # Check if Hadoop is already running
    if check_service "Hadoop" "jps | grep -q NameNode"; then
        echo "Hadoop is already running"
    else
        echo "Starting HDFS..."
        start-dfs.sh
        
        echo "Starting YARN..."
        start-yarn.sh
        
        # Wait for services to start
        sleep 10
        
        if check_service "Hadoop" "jps | grep -q NameNode"; then
            echo "✓ Hadoop started successfully"
        else
            echo "✗ Failed to start Hadoop"
            exit 1
        fi
    fi
}

# Function to start Cassandra
start_cassandra() {
    echo "Starting Cassandra..."
    
    # Check if Cassandra is already running
    if check_service "Cassandra" "pgrep -f cassandra"; then
        echo "Cassandra is already running"
    else
        echo "Starting Cassandra in background..."
        cassandra > /dev/null 2>&1 &
        
        # Wait for Cassandra to start
        echo "Waiting for Cassandra to start..."
        sleep 30
        
        if check_service "Cassandra" "pgrep -f cassandra"; then
            echo "✓ Cassandra started successfully"
        else
            echo "✗ Failed to start Cassandra"
            exit 1
        fi
    fi
}

# Function to run MapReduce jobs
run_mapreduce() {
    echo "Running MapReduce jobs..."
    ./run_mapreduce_jobs.sh
    
    if [ $? -eq 0 ]; then
        echo "✓ MapReduce jobs completed successfully"
    else
        echo "✗ MapReduce jobs failed"
        exit 1
    fi
}

# Function to setup Cassandra schema
setup_cassandra_schema() {
    echo "Setting up Cassandra schema..."
    
    # Wait a bit more for Cassandra to be fully ready
    sleep 10
    
    # Create schema
    cqlsh -f cassandra_schema.cql
    
    if [ $? -eq 0 ]; then
        echo "✓ Cassandra schema created successfully"
    else
        echo "✗ Failed to create Cassandra schema"
        exit 1
    fi
}

# Function to insert data into Cassandra
insert_cassandra_data() {
    echo "Inserting data into Cassandra..."
    python3 insert_to_cassandra.py
    
    if [ $? -eq 0 ]; then
        echo "✓ Data inserted into Cassandra successfully"
    else
        echo "✗ Failed to insert data into Cassandra"
        exit 1
    fi
}

# Function to query Cassandra
query_cassandra() {
    echo "Querying Cassandra for business insights..."
    python3 query_cassandra.py
    
    if [ $? -eq 0 ]; then
        echo "✓ Cassandra queries completed successfully"
    else
        echo "✗ Failed to query Cassandra"
        exit 1
    fi
}

# Main execution flow
main() {
    echo "Starting complete project execution..."
    echo ""
    
    # Step 1: Start Hadoop
    echo "Step 1: Starting Hadoop services"
    start_hadoop
    echo ""
    
    # Step 2: Start Cassandra
    echo "Step 2: Starting Cassandra"
    start_cassandra
    echo ""
    
    # Step 3: Run MapReduce jobs
    echo "Step 3: Running MapReduce jobs"
    run_mapreduce
    echo ""
    
    # Step 4: Setup Cassandra schema
    echo "Step 4: Setting up Cassandra schema"
    setup_cassandra_schema
    echo ""
    
    # Step 5: Insert data into Cassandra
    echo "Step 5: Inserting data into Cassandra"
    insert_cassandra_data
    echo ""
    
    # Step 6: Query Cassandra
    echo "Step 6: Querying Cassandra for insights"
    query_cassandra
    echo ""
    
    echo "============================================================"
    echo "🎉 PROJECT EXECUTION COMPLETED SUCCESSFULLY! 🎉"
    echo "============================================================"
    echo ""
    echo "Summary of what was accomplished:"
    echo "✓ Hadoop services started and running"
    echo "✓ Cassandra database started and running"
    echo "✓ Sales data processed using MapReduce"
    echo "✓ Processed data stored in Cassandra"
    echo "✓ Business insights generated and displayed"
    echo ""
    echo "You can now:"
    echo "- View the results in the terminal output above"
    echo "- Connect to Cassandra manually: cqlsh"
    echo "- Run additional queries: python3 query_cassandra.py"
    echo "- Check HDFS data: hdfs dfs -ls /user/project/output/"
    echo ""
    echo "To stop services:"
    echo "- Stop Hadoop: stop-dfs.sh && stop-yarn.sh"
    echo "- Stop Cassandra: pkill -f cassandra"
    echo "============================================================"
}

# Run main function
main
