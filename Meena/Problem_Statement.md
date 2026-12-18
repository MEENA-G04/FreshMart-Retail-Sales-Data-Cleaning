# Hands-On Assignment: Meena — FreshMart Retail Sales Data Cleaning

## Scenario
You are working as a Junior Data Analyst at **FreshMart Online Store**. Your manager exported last week's sales data into `retail_sales_raw.csv`, but the file was pulled from multiple checkout terminals and has several data quality issues.

Before the finance team can calculate total revenue or build a dashboard, you need to **clean and standardize** this dataset into a reliable output file.

---

## Dataset
- **Input File:** `retail_sales_raw.csv` (24 rows, 9 columns)
- **Columns:** `OrderID`, `OrderDate`, `CustomerName`, `Category`, `Quantity`, `UnitPrice`, `Discount`, `PaymentMethod`, `OrderStatus`

---

## Your Tasks (Step-by-Step)
1. **Protect the Raw Data:**
   - Never overwrite `retail_sales_raw.csv`. Work on a copy and save your final cleaned output as `retail_sales_clean.csv`.
2. **Remove Duplicate Rows:**
   - Find and remove exact duplicate order rows.
   - Verify the row count drops from **24 rows** to **21 unique rows**.
3. **Clean `CustomerName`:**
   - Remove leading, trailing, and extra internal spaces (e.g., `"  ananya   rao "` → `"Ananya Rao"`).
   - Standardize all names to **Title Case** (`PROPER` in Excel / `.title()` in Python).
4. **Handle Blank `Discount` Values:**
   - Fill all blank `Discount` cells with `0.00` (or `0%` if formatting as percentage in Excel).
   - Document this assumption in your Cleaning Log (*"Assumed blank Discount = 0.00"*).
5. **Standardize `PaymentMethod`:**
   - Trim extra spaces and fix inconsistent casing/spelling so only **4 clean categories** remain:
     - `UPI`
     - `Card`
     - `Cash`
     - `Net Banking`
6. **Standardize `OrderStatus`:**
   - Trim spaces and standardize casing so only **4 clean values** remain:
     - `Delivered`, `Pending`, `Cancelled`, `Returned`
7. **Write a Cleaning Log:**
   - Note down how many duplicates were removed, how many blank discounts were filled, and what text standardization rules you applied.

---

## Expected Output
- **Output File:** `retail_sales_clean.csv`
- **Row Count:** **21 unique rows** (plus 1 header row)
- **Quality Check:** No extra spaces, no blank `Discount` cells, `CustomerName` in Title Case, `PaymentMethod` has only 4 unique values, and `OrderStatus` has only 4 unique values.

---

## Bonus Challenge (Optional)
- In Excel, add **Data Validation** (drop-down list) on `OrderStatus` so future entries only allow `Delivered,Pending,Cancelled,Returned`.
- Or write a short **SQL query** or **Python script** that produces the same `retail_sales_clean.csv`.
