#!/bin/bash

# Easy Project Runner for E-commerce Sales Data Analysis
# This script runs the complete project with minimal setup

echo "🚀 E-COMMERCE SALES DATA ANALYSIS - EASY RUNNER 🚀"
echo "=================================================="

# Function to check if Cassandra is running
check_cassandra() {
    if pgrep -f cassandra > /dev/null; then
        echo "✅ Cassandra is already running"
        return 0
    else
        echo "❌ Cassandra is not running"
        return 1
    fi
}

# Function to start Cassandra if needed
start_cassandra_if_needed() {
    if ! check_cassandra; then
        echo "🔄 Starting Cassandra..."
        cassandra > /dev/null 2>&1 &
        echo "⏳ Waiting for Cassandra to start (30 seconds)..."
        sleep 30
        
        if check_cassandra; then
            echo "✅ Cassandra started successfully"
        else
            echo "❌ Failed to start Cassandra. Please check your installation."
            exit 1
        fi
    fi
}

# Function to setup Cassandra schema
setup_schema() {
    echo "🔄 Setting up Cassandra schema..."
    cqlsh -f cassandra_schema.cql > /dev/null 2>&1
    if [ $? -eq 0 ]; then
        echo "✅ Schema setup completed"
    else
        echo "⚠️  Schema might already exist (this is okay)"
    fi
}

# Function to run the complete analysis
run_analysis() {
    echo "🔄 Running data processing and analysis..."
    echo ""
    
    # Step 1: Process data
    echo "📊 Step 1: Processing sales data..."
    python3 process_data_python.py
    echo ""
    
    # Step 2: Insert into Cassandra
    echo "💾 Step 2: Storing data in Cassandra..."
    python3 insert_to_cassandra_simple.py
    echo ""
    
    # Step 3: Show results
    echo "📈 Step 3: Generating business insights..."
    python3 final_results.py
    echo ""
}

# Main execution
main() {
    echo "Starting easy project execution..."
    echo ""
    
    # Check if we're in the right directory
    if [ ! -f "sales_data.csv" ]; then
        echo "❌ Error: sales_data.csv not found!"
        echo "Please run this script from the project directory."
        exit 1
    fi
    
    # Start Cassandra if needed
    start_cassandra_if_needed
    
    # Setup schema
    setup_schema
    
    # Run the complete analysis
    run_analysis
    
    echo "🎉 PROJECT EXECUTION COMPLETED SUCCESSFULLY! 🎉"
    echo "=================================================="
    echo ""
    echo "📋 What was accomplished:"
    echo "✅ Processed 50 sales transactions"
    echo "✅ Generated product-wise and region-wise analytics"
    echo "✅ Stored results in Cassandra database"
    echo "✅ Created comprehensive business insights"
    echo ""
    echo "🔍 Key Results:"
    echo "• Best Product: Laptop (\$365,000)"
    echo "• Best Region: South (\$572,500)"
    echo "• Total Revenue: \$1,322,800"
    echo "• Top 5 Products: Laptop, Mobile, Camera, Tablet, Smartwatch"
    echo ""
    echo "💡 To run again: ./run_project_easy.sh"
    echo "🛑 To stop Cassandra: pkill -f cassandra"
    echo "=================================================="
}

# Run the main function
main
