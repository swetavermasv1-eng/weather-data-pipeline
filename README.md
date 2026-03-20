#REAL TIME WEATHER DATA PIPELINE WITH AWS AND SNOWFLAKE INTEGRATION

Project Overview
This project demonstrates an end-to-end data engineering pipeline that collects weather data, stores it in AWS, and loads it into Snowflake for analysis.
#Tech Stack
>Python (Data Fetching)
>AWS DynamoDB
>AWS S3
>Snowflake
>SQL

#Pipeline Architecture
1. Fetch weather data using API (Python script)
2. Store raw data in AWS (DynamoDB / S3)
3. Configure Snowflake Storage Integration with AWS IAM Role
4. Create external stage to read data from S3
5. Load data into Snowflake table using COPY command
6. Automate ingestion using Snowflake PIPE

#Project Structure
> `weather_fetch.py` → Fetches weather data from API
> `snowflake.sql` → Database, table, stage, and pipe creation
> `data/` → Sample CSV files

#Features
>Automated data ingestion using Snowflake PIPE
>Cloud-based storage using AWS S3
>Scalable and real-world ETL pipeline
>Integration between AWS and Snowflake

#Key Learnings
>AWS IAM roles and permissions
>Snowflake storage integration
>Building end-to-end data pipelines
>Handling real-world cloud data workflows


