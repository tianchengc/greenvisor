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

## Workspace Files & Directories

The `visor-home-office` skill requires **only two essential locations** in the user's workspace:
- **`profile.md`**: Living memory file storing business profiles, property dimensions, telecom ratios, and routing rules.
- **`Reports/`**: Directory where generated CPA Tax Breakdown Markdown reports are stored.

---

## Step-by-Step Guided Interview Protocol ("Grill-Me" Style)

**CRITICAL RULE:** Do NOT dump long walls of text or ask many questions in plain text at once. Conduct a step-by-step guided conversation—use structured interactive multiple-choice question UI modals (`ask_question`) with clear options to let the user select answers effortlessly.

### Step 1: Jurisdiction & Tax Year
Ask the user via interactive selection options:
1. **Tax Jurisdiction:** Canada (CRA T2125), United States (IRS 8829), or Other region?
2. **Target Tax Year:** 2025, 2026, or 2024?

### Step 2: Business Entity & Property Address
Ask the user to confirm:
- **Business Name:** e.g., Default_Business or custom company name.
- **Physical Property Address:** Full address (street, city, province/state, postal/zip code).

### Step 3: Smart Property & Room Area Estimation (Zero-Friction UX)
**DO NOT force the user to provide exact square footage.** Most users do not know their exact home or room square footage.
1. **Property Type / Address Search:** Ask for property address or property type (e.g. 1-Bed Condo, 2-Bed Condo, Townhouse, Detached 3-Bed House, Detached 4-Bed House). If an address is provided, search online for public property specs. Otherwise, use standard property benchmarks:
   - *1-Bed Condo:* ~700 sq ft | *2-Bed Condo:* ~1,000 sq ft | *Townhouse:* ~1,800 sq ft | *Detached House:* ~2,500 sq ft
2. **Office Room Type:** Ask which room/space is used for the home office (e.g., Dedicated Bedroom ~120 sq ft, Spare Room ~100 sq ft, Basement Room ~200 sq ft, Corner Desk in Living Room ~40 sq ft).
3. **Estimation & One-Click Confirmation:** Estimate the Total Home Sq Ft, Office Sq Ft, and Spatial Ratio %, and present the estimated numbers via `ask_question` for the user to simply **Confirm or Tweak**.

### Step 4: Facility & Housing Expenses
Ask for annual (or monthly) costs:
- Mortgage Interest paid (or Rent paid).
- Property Taxes.
- Utilities (Electricity, Gas/Heating, Water) and Home Insurance.

### Step 5: Telecom Expenses & Business Ratios
Ask for annual (or monthly) costs & business usage %:
- Broadband Wi-Fi bill & Business Usage % (e.g. 70%).
- Cell Phone bill & Business Usage % (e.g. 50%).

### Step 6: Calculation & Report Generation
1. Calculate Spatial Ratio: $\text{Spatial Ratio \%} = \frac{\text{Office Area}}{\text{Total Area}} \times 100\%$
2. Calculate itemized deductible expenses.
3. Update `profile.md` with the verified parameters.
4. Save the finalized report in `Reports/YYYY_[BusinessName]_Home_Office_CPA_Breakdown.md`.

---

## Reference Manuals
For detailed statutory tax rules, consult:
- Canadian CRA Rules: `references/cra_t2125_guide.md`
- US IRS Rules: `references/irs_8829_guide.md`
