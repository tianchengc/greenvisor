# GreenVisor Home Office Living Memory & Routing Rules

## Business Entities & Profiles

### 1. [Business_Entity_Name]
- **Jurisdiction:** [Pending - e.g. CRA_CANADA / IRS_USA]
- **Status:** ACTIVE
- **Profile:** [Pending - e.g. Freelance / Small Business Consulting]
- **Payment Cards:** [Pending]
- **Categories:**
  - Cost of Goods Sold
  - Operating Expenses
  - Home Office Expenses (Spatial Indirect & Telecom)

## Home Office Profiles

### [Business_Entity_Name] Home Office Profile (Tax Year YYYY)
- **Tax Jurisdiction:** [Pending - e.g. CRA_CANADA / IRS_USA]
- **Property Address:** [Pending]
- **Property Type:** [Pending - e.g. Detached House / Townhouse / Condo]
- **Total Property Area:** [Pending - e.g. sq ft]
- **Dedicated Office Area:** [Pending - e.g. sq ft]
- **Spatial Business Ratio:** [Pending - %]
- **Telecom Usage Ratios:**
  - Home Broadband Wi-Fi: [Pending - % Business Use]
  - Mobile Phone: [Pending - % Business Use]

### Annual Home Office Expenses (Tax Year YYYY)
- **Mortgage Interest / Rent:** [Pending]
- **Property Tax:** [Pending]
- **Water Utility:** [Pending]
- **Heating Gas Utility:** [Pending]
- **Electricity Utility:** [Pending]
- **Home Insurance:** [Pending]
- **Maintenance & Repairs:** [Pending]
- **Home Broadband Wi-Fi:** [Pending]
- **Mobile Phone Plan:** [Pending]
- **Current Verified Claim:** **$0.00**

### Processed Files Audit Trail (Tax Year YYYY)
| File Name | Category | Period / Date | Extracted Total | Status |
| :--- | :--- | :--- | :--- | :--- |
| *e.g. 2025_water_utility_bills.csv* | *Water Utility* | *6 Bimonthly Bills (2025)* | *$752.82* | *Logged* |

## Learned Custom Rules
- Water bills from City / Utility Provider default to Spatial Indirect Water Utility.
- Any purchase from Gas or Hydro utilities defaults to Spatial Indirect Utilities.
- Rogers / Bell / ISP bills default to Telecom Wi-Fi split.
- Property taxes default to Spatial Indirect Property Taxes.
- Home Insurance defaults to Spatial Indirect Housing.
