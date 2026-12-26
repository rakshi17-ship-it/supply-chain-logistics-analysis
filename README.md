# supply-chain-logistics-analysis
End-to-end Supply Chain and Logistics Performance Analysis using Python, PostgreSQL and Power BI.

# Supply Chain & Logistics Performance Analysis

## Project Overview
An end-to-end data analytics project designed to evaluate supply chain efficiency, shipping performance, delivery delays, sales and profitability using Python, PostgreSQL and Power BI.

## Business Objectives
- Identify factors contributing to late deliveries.
- Evaluate shipping modes and market performance.
- Analyze sales, profitability and customer segments.
- Identify high-performing product categories.
- Develop actionable recommendations to improve logistics efficiency.

## Dataset
- Source: [DataCo Smart Supply Chain Dataset](https://data.mendeley.com/datasets/8gx2fvg2k6/3)
- Total records: 180,519
- Original columns: 53
- Unique orders: 65,752

## Tools & Technologies
- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **SQL:** PostgreSQL, pgAdmin
- **Power BI:** DAX, Power Query, interactive dashboards
- **GitHub:** Project documentation and version control

## Project Workflow
1. Data cleaning and preprocessing
2. Data validation and feature engineering
3. Exploratory data analysis using Python
4. Business analysis using SQL
5. Interactive dashboard development using Power BI
6. Business insights and recommendations

## Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Orders | 65,752 |
| Total Sales | 31.64M |
| Total Profit | 3.81M |
| Profit Margin | 12.03% |
| Late Orders | 36,048 |
| Late Delivery Rate | 57.31% |
| Cancelled Orders | 2,855 |
| Total Customers | 20,261 |

*The late delivery rate excludes cancelled orders.*

## Power BI Dashboard

The interactive dashboard consists of three pages:

### 1. Executive Overview
Overall business performance, monthly order trends, market sales and delivery status.

### 2. Logistics Performance
Shipping delays, delivery risk, shipping mode performance and product categories affected by late deliveries.

### 3. Sales & Profitability
Sales and profit trends, customer segment performance, market profitability and top-performing product categories.

[View Dashboard Screenshots](./dashboard_screenshots/)

## Key Findings
- 57.31% of non-cancelled orders experienced late delivery.
- Second Class shipping recorded the highest average late shipping delay of 2.50 days.
- Europe generated the highest sales, approximately 9.35M.
- Fishing was the most profitable product category.
- The Consumer segment contributed approximately 16.42M in sales.

## Business Recommendations
- Review shipping schedules and delivery commitments.
- Prioritize improvements in high-delay shipping modes.
- Investigate product categories with frequent delivery delays.
- Strengthen inventory planning and logistics coordination.
- Monitor market-level profitability and delivery performance regularly.

## How to Run the Project
1. Download the source dataset and place it in the project folder.
2. Install Python dependencies using `pip install -r requirements.txt`.
3. Run `01_data_cleaning.py`.
4. Run `02_exploratory_data_analysis.py`.
5. Import the cleaned dataset into PostgreSQL and execute `03_business_analysis.sql`.
6. Open the Power BI report locally and update the data source path if required.

## Author
Rakshitha  
Data Analyst
