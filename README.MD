# 📊 DataCo Supply Chain Analytics

An end-to-end Data Analytics and Business Intelligence project using **Python, SQL, MySQL, Excel, and Power BI** to analyze supply chain operations, sales performance, profitability, shipping efficiency, and delivery risks.

## 📌 Project Overview

This project explores the DataCo SMART Supply Chain dataset to transform raw operational data into meaningful business insights.

The analysis focuses on:

- Sales and revenue performance
- Product and market profitability
- Customer contribution
- Shipping efficiency
- Delivery performance and late-delivery risk
- Operational factors associated with shipping delays

The project follows an end-to-end analytics workflow, from data cleaning and exploratory analysis to SQL business analysis and interactive Power BI dashboards.

### Project Workflow

**Raw Data → Data Cleaning → Exploratory Data Analysis → SQL Business Analysis → MySQL → Power BI Dashboard → Business Insights → Recommendations**

---

## 🎯 Business Objectives

- Analyze sales, revenue, profit, and order performance.
- Measure late-delivery risk and delivery performance.
- Evaluate shipping-mode efficiency.
- Analyze shipping delays across markets and product categories.
- Identify high-performing markets.
- Evaluate product-category profitability.
- Identify high-revenue customers.
- Analyze monthly profitability trends.
- Investigate factors associated with late deliveries.
- Develop interactive Power BI dashboards.
- Generate actionable business recommendations.

---

## 📊 Dataset

**Dataset:** DataCo SMART Supply Chain for Big Data Analysis

**Original Project Dataset:** [DataCo SMART Supply Chain – Kaggle](https://www.kaggle.com/datasets)

The dataset contains supply-chain information related to customers, orders, products, sales, shipping, markets, and delivery performance.

### Dataset Handling

The project uses sample datasets for repository demonstration and workflow reproducibility.

The repository includes:

- Raw sample dataset
- Cleaned sample dataset in Excel format
- Cleaned sample dataset in CSV format

The complete original dataset is not included in this repository.

---

## 🐍 Python – Data Cleaning & Exploratory Data Analysis

Python was used for data inspection, data-quality analysis, cleaning, transformation, and exploratory data analysis.

### Libraries Used

- Python
- Pandas
- Matplotlib
- Seaborn
- OpenPyXL

### Data Inspection

The following checks were performed:

- Dataset shape and structure
- Missing-value analysis
- Duplicate-row analysis
- Data-type validation
- Descriptive statistics
- Unique-value analysis

### Data Cleaning

The cleaning process included:

- Removing unnecessary and sensitive columns.
- Handling missing values in customer information.
- Converting order and shipping dates into datetime format.
- Validating data types.
- Preparing the cleaned dataset for further analysis.

The cleaned data was exported into CSV and Excel formats for downstream analysis.

---

## 📈 Python Visualizations

Four exploratory visualizations were generated using Matplotlib and Seaborn.

| Visualization | Description |
|---|---|
| Delivery Status Distribution | Examines orders across delivery statuses. |
| Late Delivery Risk | Compares orders with and without identified late-delivery risk. |
| Shipping Mode | Analyzes order volume across shipping methods. |
| Sales Distribution | Examines transaction-level sales distribution. |

These visualizations provide an initial understanding of sales patterns, shipping methods, and delivery performance.

---

## 🗄️ SQL & MySQL – Business Analysis

MySQL was used to store the cleaned dataset and perform business-focused analysis.

**Database:** `dataco_supply_chain`

**Table:** `datacosupplychain_clean_sql`

### SQL Concepts Demonstrated

- CREATE DATABASE
- USE
- SELECT
- COUNT()
- SUM()
- AVG()
- ROUND()
- GROUP BY
- HAVING
- ORDER BY
- LIMIT
- YEAR()
- MONTH()

### Business Analysis Performed

**1. Shipping Mode Performance**

Analyzed total orders, late orders, and late-delivery percentages across shipping modes.

**2. Profit by Market**

Calculated total profit and order counts across different markets to evaluate market-level performance.

**3. Category Profitability**

Analyzed average profit per order by product category and identified categories requiring further profitability investigation.

**4. Top 10 Customers**

Ranked customers based on revenue contribution to identify high-value customers.

**5. Monthly Profit Trend**

Calculated monthly profit using order dates to evaluate profitability trends over time.

---

## 📊 Power BI – Interactive Dashboard

Power BI was used to develop an interactive Supply Chain Business Intelligence Dashboard connected to the MySQL database.

The report contains three analytical pages.

### 1️⃣ Executive Overview

Provides a high-level view of overall business performance.

**KPIs**

- Total Revenue
- Total Profit
- Total Orders
- Late Delivery Percentage

**Dashboard Visuals**

- Sales by Market
- Sales and Profit Trend
- Late Delivery Percentage by Shipping Mode
- Profit by Category
- Orders by Customer Segment
- Orders by Delivery Status

### 2️⃣ Shipping Performance

Focuses on shipping efficiency and delivery performance.

**KPIs**

- Total Orders
- Late Orders
- Average Shipping Days
- Average Shipping Delay

**Dashboard Visuals**

- Late Delivery Percentage over Time
- Average Shipping Delay by Market
- Average Shipping Delay by Shipping Mode
- Average Shipping Delay by Category
- Orders by Shipping Mode
- Average Shipping Delay Trend

### 3️⃣ Root Cause Drill Down

Focuses on investigating factors associated with delivery risk.

**KPIs**

- Late Orders
- Average Shipping Days
- Late Delivery Percentage
- Average Shipping Delay

**Dashboard Visuals**

- Decomposition Tree
- Late Orders by Market
- Late Delivery Percentage by Shipping Mode
- Late Delivery Percentage by Market and Shipping Mode
- Geographic Delivery-Risk Analysis
- Market-Level Comparisons

The Decomposition Tree supports interactive drill-down analysis across different business dimensions to investigate delivery-risk patterns.

### MySQL Integration

The Power BI report uses the MySQL database as its data source through the MySQL connector.

This establishes the following data flow:

**Python → Cleaned Dataset → MySQL → Power BI**

---

## 📌 Key Business Insights

**1. Delivery Performance is an Operational Concern**

The analysis identifies late-delivery risk as an important supply-chain performance issue that requires continuous monitoring.

**2. Shipping Delays Affect Delivery Efficiency**

Comparing actual and scheduled shipping performance helps identify opportunities to improve delivery planning.

**3. Shipping Mode Influences Delivery Risk**

Different shipping modes demonstrate different delivery-risk patterns. Shipping-mode selection should be evaluated alongside operational capacity and delivery commitments.

**4. High-Volume Shipping Segments Require Attention**

Improving performance in high-volume shipping segments can have a meaningful impact on overall supply-chain efficiency.

**5. Market Profitability Varies**

Market-level analysis helps identify stronger-performing regions and areas requiring further investigation.

**6. High-Value Customers Matter**

Customer revenue analysis helps identify important customer segments and supports customer-retention decisions.

**7. Sales Distribution Contains High-Value Transactions**

Transaction-level sales analysis helps understand the distribution of sales values and the contribution of higher-value transactions.

---

## 💡 Business Recommendations

Based on the analysis:

- Investigate high-risk shipping modes and their operational causes.
- Reduce shipping delays through better delivery planning.
- Analyze late deliveries by market to identify geographic bottlenecks.
- Monitor high-volume shipping segments.
- Improve delivery planning for high-risk markets and shipping modes.
- Protect high-value customers through proactive service monitoring.
- Investigate high-value transactions to understand their business drivers.
- Monitor monthly profitability trends.
- Use Power BI drill-down analysis to investigate delivery-risk factors.
- Continuously monitor delivery KPIs to measure operational improvements.

---

## 🛠️ Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Data Cleaning and Exploratory Data Analysis |
| Pandas | Data Manipulation |
| Matplotlib | Data Visualization |
| Seaborn | Exploratory Visualization |
| MySQL | Database Management |
| SQL | Business Analysis |
| Power BI | Interactive Dashboard Development |
| Excel | Dataset Preparation |
| Git & GitHub | Version Control and Project Hosting |

---

## 🔄 End-to-End Workflow

```text
Original Raw Dataset
        |
        v
Data Inspection
        |
        v
Python Data Cleaning
        |
        v
Exploratory Data Analysis
        |
        v
Cleaned Dataset (CSV / Excel)
        |
        v
MySQL Database
        |
        v
SQL Business Analysis
        |
        v
Power BI Integration
        |
        v
Interactive Dashboard Development
        |
        v
Business Insights
        |
        v
Business Recommendations
```

---

## 📁 Repository Structure

```text
DataCo-Supply-Chain-Analytics/
│
├── README.md
│
├── 01_Data_Sample/
│   └── Dataco_sample..xlsx
│
├── 02_Data_Cleaned_Sample/
│   ├── Dataco_Cleaned_Ishita.xlsx
│   └── Dataco_Cleaned_Ishita.csv
│
├── 03_Python/
│   └── end to end project.py
│
├── 04_Visualizations/
│   ├── Delivery_Status.png
│   ├── Late_Delivery_Risk.png
│   ├── Sales_Distribution.png
│   └── Shipping_Mode.png
│
├── 05_SQL/
│   └── SQL analysis files
│
├── 06_PowerBI/
│   └── DataCo_Supply_Chain_MySQL.pbix
│
└── 07_Report/
    └── Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/IshitaGujarathi/DataCo-Supply-Chain-Analytics.git
cd DataCo-Supply-Chain-Analytics
```

### 2. Install Python Dependencies

```bash
pip install pandas matplotlib seaborn openpyxl
```

### 3. Run the Python Script

```bash
python "03_Python/end to end project.py"
```

Make sure the input dataset path in the Python script matches your local project directory.

### 4. Set Up MySQL

1. Install MySQL Server and MySQL Workbench.
2. Create the database:

```sql
CREATE DATABASE dataco_supply_chain;
```

3. Import the cleaned CSV dataset into MySQL.
4. Create or import the table named `datacosupplychain_clean_sql`.
5. Execute the SQL analysis queries.

### 5. Open the Power BI Dashboard

Open:

`06_PowerBI/DataCo_Supply_Chain_MySQL.pbix`

Configure the MySQL connection using your own server details and credentials.

**Note:** Never upload database passwords or private credentials to GitHub.

---

## 🎓 Project Outcome

This project demonstrates an end-to-end Data Analyst workflow, covering:

- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Python Programming
- Pandas
- Matplotlib
- Seaborn
- SQL
- MySQL
- Power BI
- Excel
- Data Visualization
- KPI Development
- Business Analysis
- Root Cause Analysis
- Dashboard Development
- Business Insight Generation
- Data-Driven Recommendations

The final analytical solution transforms supply-chain data into an interactive Business Intelligence solution that helps stakeholders understand revenue, profitability, delivery performance, shipping efficiency, customer contribution, market performance, and operational risks.

---

## 👩‍💻 Author

**Ishita Gujarathi**

Computer Engineering Student | Aspiring Data Analyst

**Technical Skills**

Python | SQL | MySQL | Power BI | Excel | Data Visualization

- GitHub: [IshitaGujarathi](https://github.com/IshitaGujarathi)
- LinkedIn: [Ishita Gujarathi](https://www.linkedin.com/in/ishita-gujarathi-370186302/)

---

## 🙏 Acknowledgements

This project was originally inspired by and adapted from [Thawfeeqa's Data Analytics Portfolio](https://github.com/Thawfeeqa/Data_Analytics_Portfolio).

The project has been customized and extended as part of my learning and portfolio development, including data preparation, MySQL integration, and Power BI connectivity.

**Dataset:** DataCo SMART Supply Chain for Big Data Analysis.

---

*If you find this project interesting, feel free to explore the repository!*
#   D a t a C o - S u p p l y - C h a i n - A n a l y t i c s  
 