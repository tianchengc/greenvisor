---
name: visor-home-office
description: Dynamic AI guidance for estimating home office business expenses, calculating spatial & telecom tax splits, enforcing Canada (CRA T2125) and US (IRS 8829) tax compliance, updating profile.md, and generating CPA-ready breakdown reports.
---

# Visor Home Office Tax Estimator & Breakdown Skill

The `visor-home-office` skill guides the AI agent (**GreenVisor**) to dynamically estimate, organize, and calculate home business tax claims for small business owners in Canada (CRA T2125 Part 7), the United States (IRS Form 8829 / Schedule C), and other international jurisdictions.

---

## Operational Guardrails & Philosophy

1. **AI Agent Intelligence First (No Rigid Restrictions):** Do not enforce rigid hardcoded templates or Python Middlewares. Read `profile.md` directly into prompt context, adapt dynamically to natural language descriptions, uploaded bill photos, or raw notes.
2. **Jurisdiction Detection:** Read `profile.md` or ask the user to identify whether the tax jurisdiction is **Canada (CRA_CANADA)**, **United States (IRS_USA)**, or other tax regions.
3. **Lawful Allocation Logic:**
   - **Spatial Indirect Expenses** (Mortgage Interest / Rent, Property Taxes, Utilities like Electricity/Gas/Water, Home Insurance, Building Repairs): Allocated by Area Ratio ($\frac{\text{Office Area}}{\text{Total Home Area}}$).
   - **Telecom Expenses** (Home Wi-Fi, Cell Phone): Allocated by Business Usage Percentage (e.g. 70% business Wi-Fi).
   - **Direct Expenses** (Office room repainting, dedicated business hardware): 100% deductible.
4. **Jurisdiction-Specific Compliance Rules:**
   - **CRA (Canada):** Enforce the rule that home office claims **cannot create or increase a business loss**. Carried-forward unused expenses must be tracked. Warn against claiming home CCA/depreciation (to protect Principal Residence Exemption).
   - **IRS (US):** Compare **Actual Expense Method (Form 8829)** against **Simplified Method** ($5/sq ft up to 300 sq ft = max $1,500) and recommend the higher tax deduction.

---

## Document Vault Structure

When running in the user's workspace, GreenVisor manages the document lifecycle across four root folders:
- **`Pending/`**: Place raw incoming receipt files/images here for processing.
- **`Processed/`**: Successfully extracted and logged receipts are archived here.
- **`Duplicates_Archive/`**: Duplicate receipts encountered during processing are moved here.
- **`Reports/`**: Generated CPA Tax Breakdown Markdown reports are saved here.

---

## Workflow Steps

```mermaid
flowchart TD
    A0["Target Workspace Directory"] --> A["Run ensure_workspace_environment()"]
    A --> B{"Check profile.md for Jurisdiction & Area"}
    B --> C["Read Expenses & Ratios from profile.md / User Prompt"]
    C --> D["AI Agent Calculates Spatial Ratio & Deductible Claims"]
    D --> E["Update profile.md Living Memory"]
    E --> F["Dynamically Compose CPA Breakdown Document in Reports/"]
```

### Step 0: Workspace Environment Initialization
Before processing tax receipts or financial notes in any workspace folder (e.g. `tax claim 2025/` or current workspace):
1. Execute `ensure_workspace_environment(workspace_dir)` to check if required folders (`Pending/`, `Processed/`, `Duplicates_Archive/`, `Reports/`) exist.
2. If any directory is missing, automatically create it.
3. If `profile.md` does not exist in the target workspace folder, automatically copy the default template from `profile_template.md`.

### Step 1: Interactive Onboarding & Dynamic Data Collection
**DO NOT assume dummy or template values** found in existing `profile.md` files (such as `100 Main St, Toronto` or template square footage). Always ask the user directly or confirm the following parameters interactively before calculating estimates:
- **Tax Region & Tax Year:** Canada (CRA T2125), United States (IRS 8829), or other tax jurisdiction, and target tax year (e.g., 2025).
- **Business Entity & Address:** Actual business name, home/office property address, city, and province/state.
- **Property Size & Dimensions:** Total finished home area and dedicated exclusive business work space (sq ft or sq m).
- **Changes in Tax Year:** Confirm whether property dimensions, address, or business usage ratios changed during the target tax year.
- **Annual / Monthly Expenses:** Actual figures for mortgage interest or rent, property taxes, utilities (electricity/gas/water), home insurance, broadband Wi-Fi, and cell phone.

### Step 2: Spatial & Usage Ratio Calculation
Perform calculations directly in prompt context:
- Spatial Area Ratio:
  $$\text{Spatial Ratio \%} = \frac{\text{Office Area}}{\text{Total Area}} \times 100\%$$
- Deductible Claim per expense:
  - $\text{Deductible Facility Cost} = \text{Expense Amount} \times \text{Spatial Ratio \%}$
  - $\text{Deductible Telecom Cost} = \text{Bill Amount} \times \text{Telecom Business Usage \%}$

### Step 3: Living Memory Persistence (`profile.md`)
Update `profile.md` under `## Home Office Profiles` with updated property dimensions, telecom ratios, and annual expense claim notes.

### Step 4: CPA-Ready Report Generation
Dynamically create a dedicated Markdown file in `Reports/YYYY-Home-Office-Tax-Breakdown.md` formatted cleanly for presentation to a tax accountant:
- Property & Allocation Summary Table
- Detailed Itemized Expense Breakdown (Total vs. Claimable)
- Tax Jurisdiction Compliance Notes (CRA T2125 Part 7 or IRS Form 8829)
- Audit Trail & Receipt References

---

## Reference Manuals
For detailed statutory tax rules, consult:
- Canadian CRA Rules: `references/cra_t2125_guide.md`
- US IRS Rules: `references/irs_8829_guide.md`
