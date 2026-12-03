"""
Sales data analysis and dashboard generator.
Requirements: pip install pandas matplotlib

Run:
  python sales_data_analysis.py
  python sales_data_analysis.py --input Sales_Analytics_Data.csv --output Sales_Dashboard.png

The dataset is synthetic sample data. The first five records match the visible
reference values; the remaining records were generated for demonstration.
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter

COLORS = {
    "Electronics": "#35a7ff", "Home Appliances": "#24bdc4",
    "Clothing": "#72c85e", "Books": "#9a79e8",
    "Beauty": "#65d4d0", "Sports": "#f2c84b"
}

def main():
    parser = argparse.ArgumentParser(description="Analyze sales CSV and create a dashboard PNG.")
    parser.add_argument("--input", default="Sales_Analytics_Data.csv", help="Input CSV path")
    parser.add_argument("--output", default="PowerBI_Sales_Analysis_Dashboard.png", help="Output PNG path")
    args = parser.parse_args()

    csv_path = Path(args.input)
    if not csv_path.exists():
        raise FileNotFoundError(f"{csv_path} not found. Put the CSV beside this script or use --input.")

    df = pd.read_csv(csv_path)
    required = ["TransactionID", "Date", "Category", "Sales", "Quantity", "Discount", "Profit"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for col in ["Sales", "Quantity", "Discount", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Date", "Category", "Sales", "Quantity", "Discount", "Profit"])

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_qty = df["Quantity"].sum()
    avg_discount = df["Discount"].mean()
    profit_margin = total_profit / total_sales if total_sales else 0

    category = (df.groupby("Category", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"),
             Quantity=("Quantity", "sum"), Transactions=("TransactionID", "nunique"))
        .sort_values("Sales", ascending=False))
    monthly = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    monthly["Month"] = monthly["Date"].astype(str)

    print("\n========== SALES ANALYSIS ==========")
    print(f"Transactions     : {df['TransactionID'].nunique():,}")
    print(f"Total Sales      : {total_sales:,.2f}")
    print(f"Total Profit     : {total_profit:,.2f}")
    print(f"Total Quantity   : {total_qty:,.0f}")
    print(f"Average Discount : {avg_discount:.2%}")
    print(f"Profit Margin    : {profit_margin:.2%}")
    print("\nSALES BY CATEGORY")
    print(category.to_string(index=False, formatters={
        "Sales": "{:,.2f}".format, "Profit": "{:,.2f}".format
    }))
    print("\nKEY FINDINGS")
    print(f"Highest sales category: {category.iloc[0]['Category']} ({category.iloc[0]['Sales']:,.2f})")
    print(f"Lowest sales category : {category.iloc[-1]['Category']} ({category.iloc[-1]['Sales']:,.2f})")
    best_month = monthly.loc[monthly["Sales"].idxmax()]
    low_month = monthly.loc[monthly["Sales"].idxmin()]
    print(f"Highest sales month   : {best_month['Month']} ({best_month['Sales']:,.2f})")
    print(f"Lowest sales month    : {low_month['Month']} ({low_month['Sales']:,.2f})")
    print("\nNote: These are illustrative results from synthetic sample data.")

    # Dark dashboard styling
    plt.rcParams.update({
        "figure.facecolor": "#0b1220", "axes.facecolor": "#111c2d",
        "savefig.facecolor": "#0b1220", "text.color": "#f3f6fb",
        "axes.labelcolor": "#d8e2f0", "xtick.color": "#c8d3e2",
        "ytick.color": "#c8d3e2", "font.family": "DejaVu Sans", "font.size": 10
    })
    fig = plt.figure(figsize=(16, 9), dpi=150)
    gs = fig.add_gridspec(3, 4, left=.045, right=.975, top=.88, bottom=.08,
                          hspace=.42, wspace=.28, height_ratios=[.75, 2.1, 1.8])
    fig.text(.045, .95, "SALES ANALYTICS DASHBOARD", fontsize=25, fontweight="bold")
    fig.text(.047, .91, f"{df['Date'].min():%d %b %Y} – {df['Date'].max():%d %b %Y}  |  "
             f"{df['TransactionID'].nunique():,} TRANSACTIONS  |  SYNTHETIC SAMPLE DATA",
             fontsize=10, color="#45b7ff", fontweight="bold")

    cards = [
        ("TOTAL SALES", f"{total_sales:,.2f}", "#35a7ff"),
        ("TOTAL PROFIT", f"{total_profit:,.2f}", "#6bd17c"),
        ("TOTAL QUANTITY", f"{total_qty:,.0f}", "#b18cff"),
        ("AVERAGE DISCOUNT", f"{avg_discount:.2%}", "#27c4c9")
    ]
    for i, (label, value, accent) in enumerate(cards):
        ax = fig.add_subplot(gs[0, i]); ax.set_axis_off()
        ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=.02,rounding_size=.04",
                     transform=ax.transAxes, facecolor="#142236", edgecolor="#263b55"))
        ax.text(.07, .70, label, transform=ax.transAxes, fontsize=10, color="#b8c8dc", fontweight="bold")
        ax.text(.07, .28, value, transform=ax.transAxes, fontsize=20, color=accent, fontweight="bold")

    # Monthly trend
    ax1 = fig.add_subplot(gs[1, :2])
    x = range(len(monthly))
    ax1.plot(x, monthly["Sales"], color="#35a7ff", marker="o", linewidth=2.6)
    ax1.fill_between(list(x), monthly["Sales"], color="#35a7ff", alpha=.13)
    ax1.set_xticks(list(x), pd.to_datetime(monthly["Date"].astype(str)).dt.strftime("%b"))
    ax1.set_title("MONTHLY SALES TREND", loc="left", fontsize=13, fontweight="bold", pad=12)
    ax1.set_ylabel("Sales")
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax1.grid(True, color="#34445a", alpha=.55)

    # Sales by category
    ax2 = fig.add_subplot(gs[1, 2:])
    cat_order = category.sort_values("Sales")
    bars = ax2.barh(cat_order["Category"], cat_order["Sales"],
                    color=[COLORS.get(c, "#35a7ff") for c in cat_order["Category"]])
    ax2.set_title("SALES BY CATEGORY", loc="left", fontsize=13, fontweight="bold", pad=12)
    ax2.set_xlabel("Sales")
    ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax2.grid(axis="x", color="#34445a", alpha=.55); ax2.set_axisbelow(True)
    for bar, value in zip(bars, cat_order["Sales"]):
        ax2.text(value, bar.get_y()+bar.get_height()/2, f"  {value:,.0f}", va="center", fontsize=8.5)

    # Profit by category
    ax3 = fig.add_subplot(gs[2, :2])
    profit_order = category.sort_values("Profit", ascending=False)
    ax3.bar(profit_order["Category"], profit_order["Profit"],
            color=[COLORS.get(c, "#35a7ff") for c in profit_order["Category"]])
    ax3.set_title("PROFIT BY CATEGORY", loc="left", fontsize=13, fontweight="bold", pad=12)
    ax3.set_ylabel("Profit"); ax3.tick_params(axis="x", rotation=18)
    ax3.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1000:.0f}K"))
    ax3.grid(axis="y", color="#34445a", alpha=.55); ax3.set_axisbelow(True)

    # Category summary table
    ax4 = fig.add_subplot(gs[2, 2:]); ax4.set_axis_off()
    ax4.set_title("CATEGORY PERFORMANCE", loc="left", fontsize=13, fontweight="bold", pad=12)
    table_df = category[["Category", "Sales", "Profit", "Quantity"]].copy()
    table_df["Sales"] = table_df["Sales"].map(lambda v: f"{v:,.2f}")
    table_df["Profit"] = table_df["Profit"].map(lambda v: f"{v:,.2f}")
    table_df["Quantity"] = table_df["Quantity"].map(lambda v: f"{v:,.0f}")
    table = ax4.table(cellText=table_df.values, colLabels=["Category", "Sales", "Profit", "Qty"],
                      cellLoc="left", colLoc="left", loc="center",
                      colWidths=[.33, .25, .25, .13])
    table.auto_set_font_size(False); table.set_fontsize(8.6); table.scale(1, 1.65)
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor("#30445d")
        cell.set_facecolor("#1d3048" if r == 0 else ("#142236" if r % 2 else "#101d2e"))
        cell.set_text_props(color="#f5f8ff" if r == 0 else "#e6edf7",
                            weight="bold" if r == 0 else "normal")

    fig.text(.045, .025, "Source: generated sample dataset | Values are illustrative, not real business records",
             fontsize=8.5, color="#8ea2bb")
    output = Path(args.output); output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, bbox_inches="tight"); plt.close(fig)
    print(f"\nDashboard image saved to: {output.resolve()}")

if __name__ == "__main__":
    main()
