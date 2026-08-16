# GreenVisor Living Memory & Expense Routing Rules

## Business Entities & Profiles

### 1. Default_Business
- **Jurisdiction:** CRA_CANADA (or IRS_USA)
- **Status:** ACTIVE
- **Profile:** Small Business Operations & Consulting
- **Payment Cards:** N/A
- **Categories:**
  - Cost of Goods Sold
  - Operating Expenses
  - Home Office Expenses (Spatial Indirect & Telecom)

## Home Office Profiles

### Default_Business Home Office Profile
- **Tax Jurisdiction:** CRA_CANADA (or IRS_USA)
- **Property Address:** 100 Main St, Toronto, ON, Canada
- **Total Property Area:** 2,000 sq ft
- **Dedicated Office Area:** 300 sq ft
- **Spatial Business Ratio:** 15.0%
- **Telecom Usage Ratios:**
  - Home Broadband Wi-Fi: 70.0% Business Use
  - Mobile Phone: 50.0% Business Use

### Annual Home Office Expenses (Notes & Claims)
- **Mortgage Interest / Rent:** $12,000.00
- **Property Tax:** $4,000.00
- **Electricity & Gas Utilities:** $2,400.00
- **Water Bill:** $800.00
- **Home Broadband Wi-Fi:** $1,000.00 (70% business split)
- **Mobile Phone Plan:** $1,200.00 (50% business split)

## Learned Custom Rules
- Any purchase from Enbridge Gas or BC Hydro defaults to Spatial Indirect Utilities.
- Rogers / Bell / Xfinity bills default to Telecom Wi-Fi split.
