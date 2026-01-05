\# Batch Data Pipeline – E-commerce Analytics



\## Objective

Process e-commerce sales data to generate aggregated insights by item type using PySpark, including basic data cleaning.



\## Tech Stack

\- Python \& PySpark

\- Databricks Community Edition

\- GitHub (code \& sample output)



\## Pipeline Overview

1\. \*\*Ingest \& Clean\*\*  

&nbsp;  - Raw CSV (`BigMart\_Sales\_clean.csv`) is uploaded to Databricks.  

&nbsp;  - Basic cleaning performed in Pandas/Databricks (e.g., remove missing values, correct data types).



2\. \*\*Transform\*\*  

&nbsp;  - Aggregate `Item\_Outlet\_Sales` by `Item\_Type` using PySpark.



3\. \*\*Output\*\*  

&nbsp;  - Small sample dataset (`item\_type\_sales\_sample.csv`) included for reference.  

&nbsp;  - Full data remains in Databricks due to CE limitations.



