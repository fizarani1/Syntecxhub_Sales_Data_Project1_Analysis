# Sales Data Analysis Project

## Project Overview
This project analyzes a sales dataset of 361 records, focusing on cleaning, preprocessing, and extracting meaningful insights. The dataset contains details of salespersons, orders, deals, returns, revenue, clients, and sales spans. The analysis demonstrates Python data handling, feature engineering, and basic performance metrics.

## Dataset Details
- **SalesPersn**: Name of the salesperson
- **Orders**: Total orders handled
- **Deals**: Number of deals closed
- **Returns**: Number of returned orders
- **Revenue**: Total revenue generated
- **Leads**: Number of leads received
- **ConvRate**: Conversion rate
- **HighDeal / MidDeal / LowDeal**: Deal breakdown
- **Clients**: Number of clients
- **Repeat**: Repeat clients
- **StartYear / EndYear**: Extracted from `Span` column
- **Sales_Length**: Difference between EndYear and StartYear
- **Top_Sale**: Maximum revenue achieved by a salesperson
- **Average_Sale**: Average revenue per salesperson

## Project Steps
1. **Load Dataset**: Read CSV file into a pandas DataFrame.
2. **Rename Columns**: Simplify column names for readability.
3. **Handle Missing Values**: Fill NaNs with zeros for numeric columns.
4. **Handle Duplicates**: Detect and remove duplicate entries.
5. **Extract Span Years**: Split `Span` column into `StartYear` and `EndYear`.
6. **Convert Data Types**: Convert relevant columns to integers for calculations.
7. **Calculate Sales Metrics**:
   - `Sales_Length = EndYear - StartYear`
   - `Top_Sale` and `Average_Sale` for each salesperson
8. **Insights**: Identify top-performing salespersons and average sales trends.

## Tools Used
- Python 3.x
- Pandas
- GitHub (for version control)

