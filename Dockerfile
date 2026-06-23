# 1. Use an image that already includes both Python and Java 17
FROM eclipse-temurin:17-jdk-focal

# 2. Install Python 3 and pip
RUN apt-get update && \
    apt-get install -y python3 python3-pip procps && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# 3. Set the working directory inside the container
WORKDIR /app

# 4. Install PySpark
RUN pip3 install --no-cache-dir pyspark

# 5. Copy your script and data into the container
COPY process_employees.py .
COPY employees.csv .

# 6. Create an output directory inside the container
RUN mkdir -p output

# 7. Run the application automatically when the container starts using python3
CMD ["python3", "process_employees.py"]