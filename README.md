<p align="center">
  <img src="assets/logo.png" width="260" alt="GreenVisor - The Chill Capybara Accountant AI">
</p>

<h1 align="center">GreenVisor 🟢🦫</h1>

<p align="center">
  <em>He says nothing. He sips his coffee. He files your home office taxes.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/stars-1.2k-111111?style=flat-square&color=2e7d32" alt="Stars">
  <img src="https://img.shields.io/badge/release-v1.0.0-111111?style=flat-square&color=2e7d32" alt="Release">
  <img src="https://img.shields.io/badge/works%20with-Claude%20%7C%20Codex%20%7C%20Antigravity-111111?style=flat-square&color=2e7d32" alt="Works with AI agents">
  <img src="https://img.shields.io/badge/jurisdiction-Canada%20CRA%20%7C%20US%20IRS-111111?style=flat-square&color=2e7d32" alt="CRA T2125 & IRS 8829">
  <img src="https://img.shields.io/badge/license-MIT-111111?style=flat-square&color=2e7d32" alt="MIT license">
</p>

<p align="center">
  <strong>100% Local Financial Privacy &middot; Zero Monthly SaaS Fees &middot; CPA-Ready Tax Reports &middot; CRA T2125 & IRS Form 8829 Compliant</strong>
</p>

---

You know him. Translucent green visor. Classic bow tie. Mug that says CPA. Sits quietly in your terminal. 

You show him a pile of water bills, electricity invoices, Wi-Fi statements, and mortgage interest receipts. He looks at them, sips his coffee, calculates your exact home office tax allocation down to the cent, updates your local SQLite ledger, and writes a clean breakdown report for your accountant.

**GreenVisor puts him inside your AI agent.**

---

## Before / After

### Before GreenVisor
You ask your AI agent how much home office expense you can write off. It asks you to fill out a 20-field spreadsheet template, hallucinates US IRS rules for a Canadian business, forgets about your water bill, and fails to store the audit trail.

### With GreenVisor
```text
User: "Agent, I live in Toronto. Total house is 2,000 sq ft, my dedicated office is 300 sq ft (15%). 
       This year I paid $12,000 mortgage interest, $4,000 property tax, $2,400 electricity, 
       $800 water bill, and $1,000 Rogers Wi-Fi (70% business use)."
```

**GreenVisor Response:**
```markdown
🟢 GreenVisor Processing Complete!

- Tax Jurisdiction: Canada Revenue Agency (CRA T2125 Part 7)
- Spatial Ratio: 15.00% (300 / 2,000 sq ft)
- Itemized Deduction:
  - Mortgage Interest: $1,800.00 claimable
  - Property Tax: $600.00 claimable
  - Electricity & Gas: $360.00 claimable
  - Water Utility: $120.00 claimable
  - Rogers Wi-Fi (70% Telecom Split): $700.00 claimable
- Total Tax Write-Off: $3,580.00

📁 Saved entry to local receipts.db
📄 CPA-Ready Breakdown Report generated at: Reports/2026_Business_Canada_Home_Office_CPA_Breakdown.md
```

---

## Key Features & Highlights

- 🦫 **Zero SaaS Subscriptions:** Operates 100% locally on your machine with a local SQLite database (`receipts.db`) and Markdown vault (`profile.md`).
- 🇨🇦 **Canadian CRA T2125 Support:** Fully supports Part 7 (Work-space-in-the-home expenses), spatial area calculations, telecom splits, and enforces the CRA *net income loss cap rule*.
- 🇺🇸 **US IRS Form 8829 Support:** Compares Actual Expense Method against the Simplified Method ($5/sq ft up to $1,500) and recommends the option that saves you the most money.
- 📄 **CPA Breakdown Generator:** Produces clear, itemized Markdown audit documents ready to send directly to your tax accountant or CPA.
- 🧠 **Dynamic AI Agent Guidance:** No rigid templates or form restrictions. Handles natural language descriptions, uploaded bill photos, and loose financial notes seamlessly.

---

## How It Works

Before logging home expenses, GreenVisor follows the **GreenVisor Decision Ladder**:

```text
1. Detect Jurisdiction   → Canada CRA T2125 or US IRS Form 8829
2. Spatial vs Telecom    → Area Ratio (Office / Total) for facilities vs Usage % for Wi-Fi/phone
3. Statutory Limits      → Enforce CRA Loss Cap / Compare IRS Actual vs Simplified Method
4. Single Source Truth   → Persist record into local SQLite receipts.db
5. Audit Documentation  → Generate CPA Breakdown Report in Reports/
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
The plugin directory contains **only** the reusable skill definitions, tax rules, and engine scripts:

```text
greenvisor/
├── plugin.json                        # Skill bundle metadata
├── README.md                          # Showcase & installation manual
├── schema.sql                         # Database schema template for receipts.db
├── assets/
│   └── logo.png                       # GreenVisor Capybara logo
├── skills/
│   └── visor-home-office/
│       ├── SKILL.md                   # AI Agent guidance & instructions
│       └── references/
│           ├── cra_t2125_guide.md     # CRA Canadian tax reference
│           └── irs_8829_guide.md      # IRS US tax reference
├── src/
│   ├── config.py                      # Environment & path configs (resolves to user workspace)
│   └── db.py                          # SQLite database engine (for general receipt processing)
└── tests/
    └── test_visor_home_office.py      # End-to-end unit test suite
```

### 2. User Active Workspace (Your Working Directory)
When installed, GreenVisor executes within the user's local working directory, reading and organizing tax documents locally:

```text
your-project-workspace/
├── Pending/                           # Drop new raw receipts / invoices here
├── Processed/                         # Audit-ready stored receipts after logging
├── Duplicates_Archive/                # Duplicate receipt files archived here
├── Reports/                           # Generated CPA Tax Breakdown reports
├── profile.md                         # Living memory profile & custom routing rules
└── receipts.db                        # SQLite database tracking all home office expense claims
```

---

## License

[MIT](LICENSE) &copy; 2026 tianchengc
