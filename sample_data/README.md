# Sample Data

This folder contains sample CSV files for testing the Dataset Cleaner & Insights Generator.

## Test Files

You can create your own test CSV files or use these examples:

### Example 1: Sales Data
```csv
date,product,sales,region,customer_age
2024-01-01,Widget A,100,North,25
2024-01-02,Widget B,,South,30
2024-01-03,Widget A,150,East,
2024-01-04,,200,West,45
```

### Example 2: Employee Data
```csv
name,department,salary,years_experience,performance_rating
John Doe,Engineering,75000,5,4.2
Jane Smith,Marketing,,3,4.8
Bob Johnson,Sales,55000,,3.9
Alice Brown,Engineering,80000,7,
```

## Creating Test Data

To test the application effectively, create CSV files with:
- **Mixed data types** (numeric, categorical, dates)
- **Missing values** in different patterns
- **Various column sizes** (small and large datasets)
- **Different missing value percentages** (< 5%, 5-30%, > 30%)

This will help you see all the features of the Dataset Cleaner in action!