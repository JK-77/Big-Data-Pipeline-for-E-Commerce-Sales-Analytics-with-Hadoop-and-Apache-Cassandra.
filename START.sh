#!/bin/bash
# Super Simple Project Starter
echo "🚀 Starting E-commerce Sales Analysis..."
python3 process_data_python.py && python3 insert_to_cassandra_simple.py && python3 final_results.py
echo "✅ Project completed! Check results above."
