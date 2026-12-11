# E-Commerce Data Cleaning, Sales Analysis & Visualization
**Internship: ** Data Science Internship — Week 1 Assignment  
**Organization: ** We Intern Pvt Ltd  
**Objective: ** Develop disciplined data cleaning, exploratory analysis, business interpretation, and visual reporting skills using real-world messy e-commerce transactional data.
---
## Dataset Description
The raw dataset (`ecommerce_sample_dirty_dataset.xlsx`) contains transactional, product, customer, and fulfilment records across an e-commerce platform. Key fields analysed include:
* **Identifiers & Dates: ** `Order ID`, `Customer ID`, `Order Date`
* **Product & Pricing: ** `Product Name`, `Category`, `Quantity`, `Unit Price`, `Discount (%), `Total Amount`, `Coupon Code`
* **Customer & Order Details: ** `Customer Age`, `Customer Gender`, `City`, `Region`, `Sales Channel`, `Payment Mode`, `Shipping Mode`, `Delivery Status`, `Rating`, `Return Flag`
---
## Tools & Libraries Used
* **Python (3.x): **
  * `pandas` — Data loading, cleaning, type casting, deduplication, and imputation
  * `numpy` — Handling invalid numerical values and `NaN` replacements
  * `openpyxl` — Exporting cleaned data and audit summaries to Excel (`.xlsx`)
* **Power BI Desktop: ** DAX measure creation (`Total Revenue`, `Total Orders`, `AOV`), interactive data modeling, and dashboard design
* **Git & GitHub: ** Version control and structured project documentation
---




## Key Steps Performed
### 1. Data Cleaning & Validation (Python)
* **Whitespace & Empty String Normalization: ** Stripped leading/trailing spaces from column headers and text fields, converting blank strings to `NaN`.
* **Deduplication: ** Identified and removed exact duplicate rows using `drop_duplicates()` while preserving the raw dataset untouched.
* **Data Type Enforcement: ** Converted `Order Date` to standard `datetime` format and cast numerical fields (`Quantity`, `Unit Price`, `Discount (%), `Total Amount`, `Customer Age`, `Rating`) to numeric types.
* **Business Logic & Range Validation: ** Replaced invalid outliers with `NaN` (e.g., `Quantity <= 0`, negative prices/amounts, discounts outside `0–100%`, customer ages outside `18–100`, and ratings outside `1–5`).
* **Missing Value Imputation: ** 
  * Imputed missing numerical fields using column **medians** to avoid skew from outliers.
  * Standardized missing categorical fields and `Customer ID` as `"Unknown"`, and missing `Coupon Code` entries as `"No Coupon"`.
* **Text Standardization: ** Applied consistent Title Case formatting across categorical columns and restored standard acronyms (e.g., `"UPI"`).
* **Audit Export: ** Exported the final dataset (`Cleaned Data`) alongside a before-and-after `Cleaning Report` sheet into `ecommerce_cleaned_dataset.xlsx`.

### 2. Exploratory Analysis & Dashboarding (Power BI)
* Built custom KPI cards, monthly trend lines, category bar charts, sales channel breakdowns, and top-product tables to evaluate business performance.
<img width="1312" height="742" alt="Screenshot 2026-12-11 142104" src="https://github.com/user-attachments/assets/17122996-1c03-44af-9fae-71991c8cf25a" />









---
## Major Findings & KPIs
### Core Business KPIs
| KPI | Value |
| :--- | :--- |
| **Total Revenue** | **199.87K** |
| **Total Orders** | **60** |
| **Total Units Sold** | **188** |
| **Average Order Value (AOV)** | **3.33K** |
| **Top-Selling Category** | **Fashion** (~80K revenue) |
| **Top Product (By Demand/Units) ** | **Sunglasses** |
| **Top Product (By Revenue) ** | **Running Shoes** (64,512.45) |

### Key Analytical Insights
* **Category Dominance: ** **Fashion** leads all categories at nearly **80K** in revenue, outperforming Electronics (~65K), Accessories (~35K), Home & Kitchen (~10K), and Stationery (~10K).
* **High Product Concentration: ** The top three revenue-generating products—**Running Shoes** (64,512.45), **Smart Watch** (35,190.00), and **Bluetooth Speaker** (29,730.20)—generate **1,29,432.65**, accounting for **~64.8%** of total revenue.
* **Seasonal Volatility: ** Monthly sales peak in **October** (~32K), **August** (~28K), and **April** (~24K), contrasted by sharp dips below 10K in **March**, **June**, and **September**.
* **Balanced Omnichannel Sales: ** Revenue is well-distributed across sales channels, led by **Website** (78.9K / 39.47%), followed by **Marketplace** (64.5K / 32.27%) and **Mobile App** (56.47K / 28.25%).
---
## Folder Structure
```text
data-science-week1-assignment/
├── data/
│   ├── raw/
│   │   └── ecommerce_sample_dirty_dataset.xlsx
│   └── cleaned/
│       └── ecommerce_cleaned_dataset.xlsx
├── notebooks/
│   └── week1_analysis.ipynb
├── outputs/
│   ├── charts/
│   └── dashboard/
│       └── dashboard-mockup.png
├── reports/
│   └── final_report.pdf
├── screenshots/
│   ├── dataset-overview.png
│   ├── missing-values-report.png
│   ├── sales-kpi-summary.png
│   └── monthly-sales-trend.png
├── README.md
└── requirements.txt
```
---
## Execution Instructions
1. **Clone the repository: **
   ```bash
   git clone <your-github-repo-url>
   cd data-science-week1-assignment
   ```
2. **Install required Python dependencies: **
   ```bash
   pip install pandas numpy openpyxl
   ```
3. **Run the data cleaning script/notebook: **
   * Update the input/output file paths if running locally, then execute `notebooks/week1_analysis.ipynb` from top to bottom to generate `data/cleaned/ecommerce_cleaned_dataset.xlsx`.
4. **View the Power BI Dashboard: **
   * Open the `.pbix` file in **Power BI Desktop** (or view `outputs/dashboard/dashboard-mockup.png`) to explore the interactive visuals.
---
## Author Details

* **Name: ** Anubhutii Dibyaa Verma
* **Role: ** Data Science Intern, We Intern Pvt Ltd
* **GitHub: ** https://github.com/anubhutiidibyaa1
* **LinkedIn: ** https://www.linkedin.com/in/anubhutii-dibyaa-verma-837418359/
