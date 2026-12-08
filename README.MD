# 📦 DataCo Supply Chain Analytics

### End-to-End Data Analytics Project | Python | SQL | MySQL | Power BI

An end-to-end data analytics project focused on understanding supply chain operations, sales performance, shipping efficiency, delivery delays, and business profitability.

I developed this project to apply practical data analytics skills across the complete data workflow — from data cleaning and exploratory analysis to SQL-based business analysis and interactive Power BI dashboards.

---

## 📌 Project Overview

Supply chain operations generate large amounts of business data. Analyzing this data helps organizations understand operational performance, identify delivery issues, and make better business decisions.

This project explores the DataCo Supply Chain dataset to uncover insights related to:

- Sales and profit performance
- Delivery status and late delivery risks
- Shipping mode efficiency
- Market-wise business performance
- Product category profitability
- Customer purchasing patterns
- Monthly profit trends

The goal is to transform raw supply chain data into meaningful business insights using Python, SQL, MySQL, and Power BI.

## 🎯 Project Objectives

- Clean and preprocess raw supply chain data.
- Perform exploratory data analysis using Python.
- Analyze business performance using SQL queries.
- Identify patterns in late deliveries and shipping efficiency.
- Evaluate sales and profitability across markets and categories.
- Develop interactive Power BI dashboards.
- Present insights that can support business decision-making.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management |
| SQL | Business data analysis |
| Power BI | Interactive dashboards |
| Excel / CSV | Data storage and processing |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
DataCo-Supply-Chain-Analytics/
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
│   └── SQL analysis queries
│
├── 06_PowerBI/
│   └── DataCo_Supply_Chain_MySQL.pbix
│
├── 07_Report/
│   └── Project documentation
│
└── README.md
```

## 🔄 Project Workflow

### 1. Data Understanding

- Loaded and explored the DataCo Supply Chain dataset.
- Examined the dataset structure, columns, and data types.
- Identified important business attributes for analysis.

### 2. Data Cleaning Using Python

Used Pandas to prepare the dataset for analysis.

Activities performed:
- Checked missing values.
- Identified duplicate records.
- Handled data quality issues.
- Prepared columns for analysis.
- Exported the cleaned dataset into Excel and CSV formats.

### 3. Exploratory Data Analysis

Performed exploratory analysis to understand the supply chain data and identify business patterns.

Areas explored:
- Sales distribution
- Delivery status
- Late delivery risk
- Shipping mode distribution
- Overall operational performance

### 4. Data Visualization

Created visualizations using Matplotlib and Seaborn.

Visualizations include:
- Delivery Status Distribution
- Late Delivery Risk Analysis
- Sales Distribution
- Shipping Mode Analysis

### 5. SQL Analysis Using MySQL

Imported the cleaned dataset into MySQL and performed business analysis using SQL queries.

Key analyses:
- Shipping mode performance
- Profit by market
- Category-wise profitability
- Top 10 customers
- Monthly profit trends

### 6. Power BI Dashboard Development

Connected Power BI with MySQL and developed an interactive report containing three dashboard pages.

**Page 1: Executive Overview**

Provides an overview of business performance through:
- Total Revenue
- Total Profit
- Total Orders
- Late Delivery Percentage
- Sales by Market
- Sales and Profit Trends
- Profit by Category
- Orders by Customer Segment
- Orders by Delivery Status

**Page 2: Shipping Performance**

Focuses on shipping efficiency and delivery operations:
- Total Orders
- Late Orders
- Average Shipping Days
- Average Shipping Delay
- Late Delivery Trends
- Shipping Mode Analysis
- Market-wise Shipping Performance

**Page 3: Root Cause Drill Down**

Helps explore the factors associated with late deliveries:
- Late Orders Analysis
- Delivery Risk by Market
- Late Delivery Percentage by Shipping Mode
- Market and Shipping Mode Comparisons
- Geographic Delivery Risk
- Decomposition Analysis

## 📊 Business Questions Answered

1. Which markets generate the highest sales and profits?
2. Which product categories contribute most to profitability?
3. Which shipping modes have higher delivery delays?
4. What percentage of orders are delivered late?
5. Who are the top customers based on sales?
6. How does profitability change over time?
7. Which markets and shipping modes require operational improvement?

## 📈 Python Visualizations

The project includes the following generated charts:

| Chart | Purpose |
|---|---|
| Delivery Status | Understand order delivery distribution |
| Late Delivery Risk | Explore late delivery patterns |
| Sales Distribution | Understand sales distribution |
| Shipping Mode | Compare shipping mode usage |

## 💡 Key Learnings

Working on this project helped me gain practical experience in:

- Data cleaning and preprocessing using Python.
- Exploratory data analysis.
- Data manipulation using Pandas.
- Writing SQL queries to solve business problems.
- Managing datasets using MySQL.
- Connecting MySQL with Power BI.
- Creating interactive dashboards.
- Understanding business KPIs and operational metrics.
- Communicating insights through data visualization.

## 🚀 How to Run the Project

### Prerequisites

Install the following:

- Python 3.x
- MySQL Server
- MySQL Workbench
- Power BI Desktop

### 1. Clone the Repository

```bash
git clone https://github.com/IshitaGujarathi/DataCo-Supply-Chain-Analytics.git
```

### 2. Navigate to the Project

```bash
cd DataCo-Supply-Chain-Analytics
```

### 3. Install Required Python Libraries

```bash
pip install pandas matplotlib seaborn openpyxl
```

### 4. Run the Python Script

```bash
python "03_Python/end to end project.py"
```

### 5. Configure MySQL

1. Open MySQL Workbench.
2. Create a database named `dataco_supply_chain`.
3. Import the cleaned dataset.
4. Execute the SQL queries available in the `05_SQL` folder.

### 6. Open the Power BI Dashboard

1. Open `DataCo_Supply_Chain_MySQL.pbix`.
2. Configure the MySQL connection.
3. Enter your local database credentials.
4. Refresh the data.

**Note:** Database credentials and local connection settings are not included in this repository.

## 🔮 Future Enhancements

- Develop predictive models for late delivery risk.
- Explore demand forecasting using machine learning.
- Add advanced business KPIs.
- Improve dashboard interactivity.
- Automate data refresh and reporting.
- Deploy an interactive analytics solution.

## 👩‍💻 About Me

**Ishita Gujarathi**

Computer Engineering Student | Aspiring Data Analyst

I am interested in data analytics, problem-solving, and transforming raw data into meaningful insights. I enjoy working with Python, SQL, databases, and visualization tools to solve practical business problems.

- **GitHub:** [IshitaGujarathi](https://github.com/IshitaGujarathi)
- **LinkedIn:** [Connect with me](https://linkedin.com/in/ishita-gujarathi-370186302/)

## 🙏 Acknowledgements

The project uses the DataCo Supply Chain dataset and builds upon the original project inspiration by Thawfeeqa.

The data preparation, analysis workflow, SQL queries, MySQL integration, visualizations, and Power BI implementation have been customized and extended as part of my learning and portfolio development.

---


**Built by Ishita Gujarathi | Data Analytics Portfolio Project**