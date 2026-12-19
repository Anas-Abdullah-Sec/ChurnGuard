# 🛡️ ChurnGuard

**Local-First Retention Telemetry, Payout Math, Lead Screening & SQLite Audit Suite**

[![Python](https://img.shields.io/badge/Python-3.10%2B-0f172a?style=for-the-badge&logo=python&logoColor=38bdf8)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-0f172a?style=for-the-badge&logo=streamlit&logoColor=ff4b4b)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/SQLite-Local%20DB-0f172a?style=for-the-badge&logo=sqlite&logoColor=60a5fa)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-0f172a?style=for-the-badge)](LICENSE)

Lightweight Streamlit + SQLite utility for small teams that need fast retention checks, transparent payout calculations, disposable-email screening, and exportable audit logs without external SaaS overhead.

## ✨ Core Modules
- **Retention Radar:** Evaluates tenure, task completion, and conversion signals into `HIGH`, `MEDIUM`, or `LOW` risk tiers with follow-up notes.
- **Payout Calculator:** Computes base pay, per-deal commission, and milestone bonuses with a clear breakdown.
- **Lead Email Check:** Validates syntax and flags known disposable email domains before queue entry.
- **Audit Trail & Exports:** Persists actions to local SQLite (`churnguard.db`) with one-click **CSV** and **JSON** exports.

## 🧱 Architecture
```text
Browser UI (Streamlit)
 ├── Retention Radar   -> Risk Rules (HIGH / MEDIUM / LOW) + Filter + Delete
 ├── Payout Calculator -> Base + (Deals * Rate) + Bonus Breakdown
 ├── Lead Email Check  -> Format Validation + Disposable Domain Check
 └── Audit Logs        -> SQLite (churnguard.db) -> JSON / CSV Export
