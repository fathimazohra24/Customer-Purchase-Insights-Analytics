# Sales Performance Analysis (Power BI)

A companion sales analytics project added to the Customer Purchase Insights repository.

## Dataset
- 551 transaction rows covering 2023
- Six categories: Electronics, Clothing, Home Appliances, Books, Beauty, Sports
- Fields: TransactionID, Date, CategoryID, Category, Sales, Quantity, Discount, Profit
- The first five transactions preserve the values visible in the original dashboard reference.
- All remaining transactions are **synthetic sample data** generated for this portfolio exercise. They are not company records or recovered original data.

## Files
- `data/Sales_Analytics_Data.csv.gz` — compressed CSV dataset; extract it to obtain `Sales_Analytics_Data.csv`
- `PowerBI/PowerBI_DAX_Measures.txt` — suggested DAX measures and visual setup
- `PowerBI/Sales_Analytics_Dark_Theme.json` — importable dark theme
- `PowerBI/PowerBI_Setup_Guide.md` — model relationships and report setup

## Power BI model
Load the extracted CSV as a table named `Sales`. Create a Calendar table in Power BI and relate `Calendar[Date]` to `Sales[Date]`. Use `Sales[Category]` for category visuals and slicers. A separate Categories dimension is optional; if created, relate it to Sales by CategoryID.

## Suggested report visuals
- KPI cards: Total Sales, Total Profit, Total Quantity, Average Discount
- Line chart: monthly sales trend
- Bar chart: sales by category
- Column chart: profit by category
- Table: category-level sales, profit and quantity
- Slicers: date and category

> **Data transparency:** This is illustrative synthetic data, intended for demonstrating data preparation, data modelling and Power BI reporting.