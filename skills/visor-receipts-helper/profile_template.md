# GreenVisor Receipts Living Memory & Routing Rules

## Business Entity & Tax Profile

### 1. Business Profile
- **Entity Name:** [Pending - e.g. ChaDynasty Inc.]
- **Tax Jurisdiction:** [Pending - e.g. CRA_CANADA / IRS_USA]
- **Industry / Business Activity:** [Pending - e.g. Consulting / Software Development]
- **Payment Cards & Accounts:**
  - [e.g. Visa 4123 - Primary Business Card]
  - [e.g. Bank Account 8892 - Operating Account]

### Configured Expense Categories & Annual Summary (Tax Year YYYY)
*(Customized per business in Step 1 — add, rename, or remove categories to match your industry)*
- **Software & Cloud Subscriptions:** $0.00
- **Advertising & Marketing:** $0.00
- **Office Supplies & Consumables:** $0.00
- **Professional, Legal & Bookkeeping:** $0.00
- **Meals & Entertainment (Gross / 50% Statutory Cap):** $0.00 (Claimable: $0.00)
- **Travel, Transit & Lodging:** $0.00
- **Subcontractors & Contract Labor:** $0.00
- **[Custom Category - e.g. Shipping / COGS / Merchant Fees / Lab Supplies]:** $0.00
- **Current Total Claimable Write-Off:** **$0.00**

### Processed Receipts Audit Trail
| File / Receipt ID | Vendor | Date | Category | Net Amount | Tax (HST/GST) | Total | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| *e.g. INV-0192.pdf* | *OpenAI* | *2025-01-15* | *Software & Subscriptions* | *$20.00* | *$2.60* | *$22.60* | *Logged* |

## Learned Merchant Routing Rules
- Any purchase from `OpenAI`, `GitHub`, `Anthropic`, `AWS`, `Google Cloud` defaults to `Software & Subscriptions`.
- Any purchase from `Google Ads`, `Meta Ads`, `Namecheap`, `GoDaddy` defaults to `Advertising & Marketing`.
- Any restaurant, cafe, or food delivery defaults to `Meals & Entertainment (50% Split)`.
- Any purchase from `Uber`, `Lyft`, `Air Canada`, `WestJet` defaults to `Travel & Lodging`.
- Any purchase from `Staples`, `Best Buy` defaults to `Office Supplies & Equipment` (under $500 threshold).
