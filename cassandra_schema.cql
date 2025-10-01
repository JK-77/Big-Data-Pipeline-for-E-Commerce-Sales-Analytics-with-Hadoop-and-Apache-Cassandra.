-- Cassandra Schema for E-commerce Sales Data Analysis
-- This file contains the CQL commands to create the keyspace and tables

-- Create keyspace
CREATE KEYSPACE IF NOT EXISTS ecommerce 
WITH replication = {
    'class': 'SimpleStrategy', 
    'replication_factor': 1
};

-- Use the keyspace
USE ecommerce;

-- Create table for product sales data
CREATE TABLE IF NOT EXISTS product_sales (
    product_name TEXT PRIMARY KEY,
    total_sales DOUBLE
);

-- Create table for region sales data
CREATE TABLE IF NOT EXISTS region_sales (
    region TEXT PRIMARY KEY,
    total_sales DOUBLE
);

-- Create table for top products (for easier querying)
CREATE TABLE IF NOT EXISTS top_products (
    rank INT PRIMARY KEY,
    product_name TEXT,
    total_sales DOUBLE
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_product_sales ON product_sales (total_sales);
CREATE INDEX IF NOT EXISTS idx_region_sales ON region_sales (total_sales);
