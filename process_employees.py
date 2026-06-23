from pyspark import SparkConf, SparkContext
import os
import shutil

def main():
    conf = SparkConf().setAppName("EmployeeProcessing").setMaster("local[*]")
    sc = SparkContext(conf=conf)

    # Read CSV and strip the header row
    raw_rdd = sc.textFile("employees.csv")
    header = raw_rdd.first() 
    data_rdd = raw_rdd.filter(lambda line: line != header)

    # Parse CSV into a row list: [id, name, department, salary]
    parsed_rdd = data_rdd.map(lambda line: line.split(',')) \
                         .map(lambda x: [int(x[0]), x[1], x[2], float(x[3])])

    # --- OPERATION 1: Sort by salary descending ---
    print("--- Employees Sorted by Salary ---")
    sorted_rdd = parsed_rdd.sortBy(lambda x: x[3], ascending=False)
    # Collect data back to driver to print to console
    for employee in sorted_rdd.collect():
        print(employee)

    # --- OPERATION 2: Total salary per department ---
    print("\n--- Total Salary by Department ---")
    # Map to (department, salary) -> reduceByKey to add salaries together
    dept_salary_rdd = parsed_rdd.map(lambda x: (x[2], x[3])).reduceByKey(lambda a, b: a + b)
    for dept in dept_salary_rdd.collect():
        print(f"Department: {dept[0]}, Total Salary: {dept[1]}")

    # --- OPERATION 3: Top 3 Highest Paid ---
    print("\n--- Saving Top 3 Highest Paid Employees ---")
    output_path = "output/top_three"
    
    # Take the top 3 rows from our already sorted RDD
    top_three_list = sorted_rdd.take(3)
    
    # Map back to a clean string format before saving so it looks nice in a text file
    top_three_strings = [f"{x[0]},{x[1]},{x[2]},{x[3]}" for x in top_three_list]
    
    # Parallelize back to RDD to use saveAsTextFile
    top_three_rdd = sc.parallelize(top_three_strings)
    
    # Clean old output path inside container if it exists to avoid errors
    if os.path.exists(output_path):
        shutil.rmtree(output_path)
        
    top_three_rdd.saveAsTextFile(output_path)
    print(f"Successfully saved top 3 earners to {output_path}")

    sc.stop()

if __name__ == "__main__":
    main()