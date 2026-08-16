<p align="center">
  <img src="assets/logo.png" width="260" alt="GreenVisor - The Chill Capybara Accountant AI">
</p>

<h1 align="center">GreenVisor 🟢🦫</h1>

<p align="center">
  <em>He says nothing. He sips his coffee. He files your small business taxes.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/stars-1.2k-111111?style=flat-square&color=2e7d32" alt="Stars">
  <img src="https://img.shields.io/badge/release-v1.0.0-111111?style=flat-square&color=2e7d32" alt="Release">
  <img src="https://img.shields.io/badge/works%20with-Claude%20%7C%20Codex%20%7C%20Antigravity-111111?style=flat-square&color=2e7d32" alt="Works with AI agents">
  <img src="https://img.shields.io/badge/jurisdiction-Canada%20CRA%20%7C%20US%20IRS-111111?style=flat-square&color=2e7d32" alt="CRA T2125 & IRS Form 8829 / Schedule C">
  <img src="https://img.shields.io/badge/license-MIT-111111?style=flat-square&color=2e7d32" alt="MIT license">
</p>

<p align="center">
  <strong>100% Local Financial Privacy &middot; Zero Monthly SaaS Fees &middot; CPA-Ready Tax Reports &middot; CRA T2125 & IRS Form 8829 / Schedule C Compliant</strong>
</p>

---

You know him. Translucent green visor. Classic bow tie. Mug that says CPA. Sits quietly in your terminal. 

You show him a pile of water bills, electricity invoices, Wi-Fi statements, mortgage interest receipts, or a messy folder of operational invoices and restaurant tabs. He looks at them, sips his coffee, calculates your exact tax write-offs down to the cent, tracks an audit manifest in pure Markdown, and writes a clean breakdown report for your CPA.

**GreenVisor puts him inside your AI agent.**

---

## The GreenVisor Skill Suite

GreenVisor provides two specialized accountant skills with dedicated, modular workspace folders:

### 1. `visor-home-office`
* **Purpose:** Calculates lawful home office tax deductions for remote business owners & freelancers.
* **Jurisdictions:** Canada CRA Form T2125 (Part 7 Work-Space-in-the-Home) & US IRS Form 8829 / Simplified Method.
* **Key Features:** Spatial area ratio calculations ($\frac{\text{Office Area}}{\text{Total Home Area}}$), telecom split allocations, 0% CCA protection for Principal Residence Exemption, and CRA loss cap tracking.
* **Workspace Folder:** `visor-home-office/` (contains `Home_Office_Files/`, `profile.md`, and direct CPA breakdown reports & PDFs).

### 2. `visor-receipts-helper`
* **Purpose:** Organizes, categorizes, and audits general business operational receipts and invoices.
* **Jurisdictions:** Canada CRA Form T2125 (Part 3C Operating Expenses) & US IRS Schedule C (Part II).
* **Key Features:** Non-destructive receipt parsing, statutory tax box mapping (Advertising, Software SaaS, Office Supplies, Legal/Prof Fees, Travel, Subcontractors), automatic 50% Meals & Entertainment cap enforcement, and sales tax / ITC tracking.
* **Workspace Folder:** `visor-receipts-helper/` (contains `Receipts_Files/`, `profile.md`, and direct CPA general ledger reports & PDFs).

---

## Before / After

### Before GreenVisor
You ask your AI agent how much tax write-off you can claim. It asks you to fill out a 20-field spreadsheet template, hallucinates US IRS rules for a Canadian business, forgets about your natural gas bill, mangles your receipt files, and fails to keep an audit trail.

### With GreenVisor
```text
User: "Run visor-home-office skill in my tax claim 2025 folder"
```

**GreenVisor Response:**
```markdown
🟢 GreenVisor Processing Complete!

- Business Entity: GreenVisor.
- Property Address: [Not Applicable]
- Tax Jurisdiction: Canada Revenue Agency (CRA T2125 Part 7)
- Spatial Ratio: 12.00% (300 / 2,500 sq ft)
- Telecom Split: 50.00% (Rogers Wi-Fi & Mobile Plan)
- Itemized Deduction:
  - Mortgage Interest: $984.61 claimable
  - Property Tax: $606.39 claimable
  - Natural Gas (Enbridge): $125.74 claimable
  - Electricity (Hydro Ottawa): $245.02 claimable
  - Water Utility: $90.34 claimable
  - Home Insurance: $143.67 claimable
  - Broadband & Mobile Telecom: $758.44 claimable
- Total Tax Write-Off: $2,954.21 CAD

📄 Audit Report generated: visor-home-office/2025_GreenVisor_Home_Office_CPA_Breakdown.pdf
```

---

## Install

Adding GreenVisor to your AI coding agent environment:

### Claude Code

```bash
/plugin marketplace add tianchengc/greenvisor
/plugin install greenvisor@greenvisor
```
*(Send as two separate prompts)*

### Codex

```bash
codex plugin marketplace add tianchengc/greenvisor
codex plugin add greenvisor@greenvisor
```

### Antigravity (AGY)

```bash
agy plugin add tianchengc/greenvisor
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add tianchengc/greenvisor
copilot plugin install greenvisor@greenvisor
```

---

## Repository & Architecture Structure

### 1. Installed Skill Package (`greenvisor/`)
The plugin directory contains **only** the reusable skill definitions, tax references, and templates:

```text
greenvisor/
├── plugin.json                                # Skill bundle metadata
├── README.md                                  # Showcase & installation manual
├── assets/
│   └── logo.png                               # GreenVisor Capybara logo
└── skills/
    ├── visor-home-office/
    │   ├── SKILL.md                           # Home office agent guidance
    │   ├── profile_template.md                # Home office profile template
    │   └── references/
    │       ├── cra_t2125_guide.md             # CRA Canadian home office tax guide
    │       └── irs_8829_guide.md              # IRS US home office tax guide
    └── visor-receipts-helper/
        ├── SKILL.md                           # Receipt helper agent guidance
        ├── profile_template.md                # General receipts profile template
        └── references/
            ├── cra_t2125_operating_expenses_guide.md # CRA operating expenses guide
            └── irs_schedule_c_guide.md        # IRS Schedule C expenses guide
```

### 2. User Active Workspace (Your Working Directory)
When installed, each skill manages a dedicated subfolder so data and reports are neatly compartmentalized:

```text
your-project-workspace
│
├── visor-home-office/
│   ├── Home_Office_Files/                     # Raw utility bills, property tax notices, mortgage statements
│   ├── profile.md                             # Dedicated Home Office Living Memory & Audit Trail
│   ├── 2025_[Entity]_Home_Office_CPA_Breakdown.md  # CPA Markdown breakdown report
│   └── 2025_[Entity]_Home_Office_CPA_Breakdown.pdf # Print-ready PDF report
│
└── visor-receipts-helper/
    ├── Receipts_Files/                        # Raw operational receipts, invoices, software bills
    ├── profile.md                             # Dedicated Receipts Living Memory, Card rules & Audit Trail
    ├── 2025_[Entity]_General_Receipts_CPA_Breakdown.md  # CPA General Ledger breakdown
    └── 2025_[Entity]_General_Receipts_CPA_Breakdown.pdf # Print-ready PDF report
```

---

## License

[MIT](LICENSE) &copy; 2026 tianchengc
