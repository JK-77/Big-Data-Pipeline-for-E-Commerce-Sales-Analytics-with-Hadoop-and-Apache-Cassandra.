#!/bin/bash

# Install Python dependencies for the project
# This script installs required Python packages

echo "Installing Python dependencies for E-commerce Sales Data Analysis..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Installing Python 3..."
    brew install python3
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi

# Install required Python packages
echo "Installing Python packages..."

# Install Cassandra driver
pip3 install cassandra-driver

# Install other useful packages
pip3 install pandas numpy matplotlib seaborn

echo "Python dependencies installation completed!"
echo ""
echo "Installed packages:"
echo "  - cassandra-driver: For connecting to Cassandra"
echo "  - pandas: For data manipulation"
echo "  - numpy: For numerical operations"
echo "  - matplotlib: For plotting"
echo "  - seaborn: For statistical visualization"
echo ""
echo "To verify installation, run:"
echo "  python3 -c 'import cassandra; print(\"Cassandra driver installed successfully\")'"
