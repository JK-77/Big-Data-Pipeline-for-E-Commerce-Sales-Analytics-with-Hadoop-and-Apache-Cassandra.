#!/bin/bash

# Setup script for Hadoop on macOS
# This script installs and configures Hadoop in pseudo-distributed mode

echo "Setting up Hadoop for E-commerce Sales Data Analysis..."

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Install Java (required for Hadoop)
echo "Installing Java..."
brew install openjdk@11

# Set JAVA_HOME
export JAVA_HOME=/opt/homebrew/opt/openjdk@11/libexec/openjdk.jdk/Contents/Home
echo 'export JAVA_HOME=/opt/homebrew/opt/openjdk@11/libexec/openjdk.jdk/Contents/Home' >> ~/.zshrc

# Install Hadoop
echo "Installing Hadoop..."
brew install hadoop

# Get Hadoop installation path
HADOOP_HOME=$(brew --prefix hadoop)
export HADOOP_HOME
echo "export HADOOP_HOME=$HADOOP_HOME" >> ~/.zshrc
echo "export PATH=\$PATH:\$HADOOP_HOME/bin:\$HADOOP_HOME/sbin" >> ~/.zshrc

# Configure Hadoop
echo "Configuring Hadoop..."

# Create necessary directories
mkdir -p $HADOOP_HOME/tmp
mkdir -p $HADOOP_HOME/hdfs/namenode
mkdir -p $HADOOP_HOME/hdfs/datanode

# Configure core-site.xml
cat > $HADOOP_HOME/etc/hadoop/core-site.xml << EOF
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <property>
        <name>fs.defaultFS</name>
        <value>hdfs://localhost:9000</value>
    </property>
    <property>
        <name>hadoop.tmp.dir</name>
        <value>$HADOOP_HOME/tmp</value>
    </property>
</configuration>
EOF

# Configure hdfs-site.xml
cat > $HADOOP_HOME/etc/hadoop/hdfs-site.xml << EOF
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <property>
        <name>dfs.replication</name>
        <value>1</value>
    </property>
    <property>
        <name>dfs.namenode.name.dir</name>
        <value>$HADOOP_HOME/hdfs/namenode</value>
    </property>
    <property>
        <name>dfs.datanode.data.dir</name>
        <value>$HADOOP_HOME/hdfs/datanode</value>
    </property>
</configuration>
EOF

# Configure mapred-site.xml
cat > $HADOOP_HOME/etc/hadoop/mapred-site.xml << EOF
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <property>
        <name>mapreduce.framework.name</name>
        <value>yarn</value>
    </property>
</configuration>
EOF

# Configure yarn-site.xml
cat > $HADOOP_HOME/etc/hadoop/yarn-site.xml << EOF
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <property>
        <name>yarn.nodemanager.aux-services</name>
        <value>mapreduce_shuffle</value>
    </property>
</configuration>
EOF

# Configure hadoop-env.sh
echo "export JAVA_HOME=$JAVA_HOME" >> $HADOOP_HOME/etc/hadoop/hadoop-env.sh

# Format HDFS
echo "Formatting HDFS..."
$HADOOP_HOME/bin/hdfs namenode -format -force

echo "Hadoop setup completed!"
echo ""
echo "To start Hadoop services, run:"
echo "  start-dfs.sh"
echo "  start-yarn.sh"
echo ""
echo "To stop Hadoop services, run:"
echo "  stop-dfs.sh"
echo "  stop-yarn.sh"
echo ""
echo "To verify installation, run:"
echo "  hadoop version"
echo "  jps"
