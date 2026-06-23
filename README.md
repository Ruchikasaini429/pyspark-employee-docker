# PySpark Employee Data Processing with Docker

A containerized Apache Spark application that processes employee data using Spark's core **RDD (Resilient Distributed Dataset)** API. The application is completely isolated and containerized using Docker, eliminating the need to manually manage local installations of Java, Python, or Spark binaries.

---

## 🚀 Features & OperationsPerformed

The application ingests raw employee data from a CSV file and performs the following core distributed computations:
1. **Salary Sorting:** Dynamically sorts all employees by salary in descending order and prints the structured results directly to the console terminal.
2. **Department Aggregation (MapReduce Pattern):** Maps rows into key-value pairs to accurately calculate and display total salary budgets per department.
3. **Top Earners Extraction:** Filters out the top three highest-paid employees across the company and saves the resulting dataset partitions cleanly into a persistent output directory.

---

## 📁 Project Structure

```text
├── employees.csv            # Employee source dataset (ID, Name, Dept, Salary)
├── process_employees.py     # Main Python script executing PySpark RDD logic
├── Dockerfile               # Build configuration blueprint for the container environment
├── README.md                # Project setup and running instructions
└── output/                  # Host-mapped directory where Spark saves output data
    └── top_three/           # Partition directory created by Spark action
        ├── _SUCCESS         # Signal file indicating data was written error-free
        └── part-00000       # The actual output containing the top 3 highest paid rows