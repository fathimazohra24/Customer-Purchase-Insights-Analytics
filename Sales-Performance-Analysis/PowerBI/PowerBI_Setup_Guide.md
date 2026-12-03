# Power BI Setup Guide

1. Extract `data/Sales_Analytics_Data.csv.gz` to get the CSV file.
2. In Power BI Desktop, choose **Get Data → Text/CSV** and load `Sales_Analytics_Data.csv`.
3. Rename the imported table to `Sales`.
4. Set Date to the Date data type; Sales and Profit to Decimal Number; Quantity to Whole Number; Discount to Decimal Number.
5. Create a Calendar table, for example with DAX:

```DAX
Calendar = CALENDAR(DATE(2023,1,1), DATE(2023,12,31))
```

6. Create a one-to-many relationship from `Calendar[Date]` to `Sales[Date]`.
7. Mark Calendar as the date table using `Calendar[Date]`.
8. Add the measures from `PowerBI_DAX_Measures.txt`.
9. Import `Sales_Analytics_Dark_Theme.json` from **View → Themes → Browse for themes**.
10. Build the visuals described in the README and DAX file.

The dataset is synthetic sample data. Use the measures as aggregations of the loaded rows; do not present the sample results as real business performance.