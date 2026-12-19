 <div align="center">

# CHURNGUARD

### Retention Intelligence. Transparent Payouts. Accountable Operations.

A local-first operational intelligence suite built with Python, Streamlit and SQLite.

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](LICENSE)

<br/>

**Monitor retention signals · Calculate earnings · Screen leads · Preserve audit records**

<br/>

![ChurnGuard Preview](assets/demo-preview.svg)

</div>

---

## 01 — Overview

**ChurnGuard** is a lightweight, local-first operations and retention management application designed to bring essential account monitoring, payout calculations, lead validation, and operational auditing into one interface.

Instead of scattering operational information across spreadsheets and disconnected tools, ChurnGuard provides a centralized workspace with a local SQLite database.

Its focus is straightforward:

- Understand account retention signals.
- Calculate payouts with transparent breakdowns.
- Identify potentially disposable email addresses.
- Maintain an auditable record of operational activity.
- Keep operational data under local control.

## 02 — System Capabilities

### Retention Radar

A centralized account monitoring module for identifying potential retention risks.

- Account tenure tracking.
- Task completion monitoring.
- Conversion signal tracking.
- Risk classification: `HIGH`, `MEDIUM`, `LOW`.
- Account filtering and management.
- Notes and account deletion.

### Payout Calculator

A transparent earnings calculation engine.

- Base pay calculation.
- Deal-based commission.
- Milestone bonus calculation.
- Itemized payout breakdown.
- Clear visibility into individual earning components.

### Lead Email Check

A lightweight email screening utility.

- Email syntax validation.
- Disposable email domain detection.
- Standard vs. potentially disposable address identification.
- Screening results recorded for operational review.

### Audit Trail & Data Export

A local persistence and reporting layer powered by SQLite.

- Structured operational records.
- SQLite-backed audit logging.
- CSV export.
- JSON export.
- Local database storage through `churnguard.db`.

---

## 03 — Architecture

ChurnGuard follows a straightforward modular architecture, with Streamlit handling the interface, independent operational modules managing their respective workflows, and SQLite providing persistent local storage.

```mermaid
flowchart TB
    A["ChurnGuard Interface<br/>Streamlit"] --> B["Retention Radar"]
    A --> C["Payout Calculator"]
    A --> D["Lead Email Check"]

    B --> E[("SQLite Database<br/>churnguard.db")]
    C --> E
    D --> E

    E --> F["Audit Logs"]
    F --> G["CSV Export"]
    F --> H["JSON Export"]

    style A fill:#172554,stroke:#3b82f6,color:#fff
    style E fill:#14532d,stroke:#22c55e,color:#fff
    style F fill:#1e293b,stroke:#64748b,color:#fff
```

**Architecture principles**

| Principle | Implementation |
|---|---|
| Local-first | Local SQLite persistence |
| Modular | Separate operational modules |
| Transparent | Itemized payout calculations |
| Auditable | Structured audit records |
| Portable | Windows launcher and Python setup |

---

## 04 — Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- Windows (for the provided batch launcher)

### Installation

Clone the repository:

```bash
git clone https://github.com/Anas-Abdullah-Sec/ChurnGuard.git
cd ChurnGuard
```

### Option A — Windows Quick Launch

```bat
Run_ChurnGuard.bat
```

### Option B — Manual Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

The application will be available through the local Streamlit server.

---

## 05 — Application Workflow

A typical ChurnGuard workflow:

**01. Monitor**

Create an account in Retention Radar and review its retention signals and assigned risk tier.

**02. Calculate**

Use Payout Calculator to determine base earnings, commissions and milestone bonuses.

**03. Screen**

Submit an email address to check its syntax and identify disposable-domain indicators.

**04. Audit**

Review recorded operational activity in the local database.

**05. Export**

Generate CSV or JSON exports for further analysis and recordkeeping.

---

## 06 — Data & Privacy

ChurnGuard is designed around local data ownership.

- Operational records are stored in a local SQLite database.
- The database file `churnguard.db` is excluded from version control through `.gitignore`.
- Runtime records are not intended to be committed to the public repository.
- CSV and JSON exports allow users to retrieve their operational data.

**Important:** Local-first storage does not automatically mean encrypted storage. Users should protect their machine and exported records appropriately.

---

## 07 — Technology Stack

| Technology | Responsibility |
|---|---|
| Python | Application logic |
| Streamlit | Interactive user interface |
| SQLite | Local database |
| CSV | Structured data export |
| JSON | Machine-readable export |
| Git | Version control |

---

## 08 — Project Structure

```text
ChurnGuard/
│
├── app.py
├── requirements.txt
├── Run_ChurnGuard.bat
├── .gitignore
├── LICENSE
│
├── assets/
│   └── demo-preview.svg
│
└── [Additional application modules]
```

*The structure above highlights the primary application files; additional modules depend on the repository implementation.*

---

## 09 — Roadmap

Potential areas for future development:

- [ ] Advanced retention analytics.
- [ ] Historical risk trend visualization.
- [ ] Configurable commission rules.
- [ ] Expanded lead screening capabilities.
- [ ] Advanced audit filtering and reporting.
- [ ] Automated database backup and recovery.

---

## 10 — Author

**Anas Abdullah**

Cybersecurity Enthusiast | Python Developer | Aspiring Security Analyst

[LinkedIn](https://www.linkedin.com/in/anas2abdullah/) · [GitHub](https://github.com/Anas-Abdullah-Sec)

---

<div align="center">

**CHURNGUARD**

*Operational clarity through transparent data and accountable workflows.*

Built with Python. Designed for local-first operations.

Licensed under the MIT License.

</div>
