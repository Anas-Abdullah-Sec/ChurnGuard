<div align="center">



\# 🛡️ ChurnGuard



\*\*Local-First Retention Telemetry, Transparent Payout Math, Lead Screening \& SQLite Audit Suite\*\*



\*Built for small teams and operations leads who want fast, verifiable checks without heavy SaaS bloat.\*



\[!\[Python](https://img.shields.io/badge/Python-3.10%2B-0f172a?style=for-the-badge\&logo=python\&logoColor=38bdf8)](https://www.python.org/)

\[!\[Streamlit](https://img.shields.io/badge/Streamlit-Internal%20App-0f172a?style=for-the-badge\&logo=streamlit\&logoColor=ff4b4b)](https://streamlit.io/)

\[!\[SQLite](https://img.shields.io/badge/SQLite-Audit%20Log-0f172a?style=for-the-badge\&logo=sqlite\&logoColor=60a5fa)](https://www.sqlite.org/)

\[!\[License](https://img.shields.io/badge/License-MIT-0f172a?style=for-the-badge)](LICENSE)



</div>



\---



\## 📌 Overview



Early-stage teams rarely fail from a lack of dashboards—they lose visibility in the \*\*first 30 days\*\* when onboarding notes live in scattered chats, commission math is disputed manually, and throwaway emails slip into lead queues.



\*\*ChurnGuard\*\* keeps four everyday operational workflows inside one lightweight Streamlit + SQLite utility:



\- \*\*Retention Radar:\*\* Track tenure, task completion, conversions, risk tier (`HIGH` / `MEDIUM` / `LOW`), and follow-up notes.

\- \*\*Payout Calculator:\*\* Model base pay, per-deal commission, and milestone bonuses with clear breakdowns.

\- \*\*Lead Email Check:\*\* Run quick format checks and flag known disposable domains.

\- \*\*Audit Trail \& Exports:\*\* Persist every action to SQLite (`audit\_logs`) with one-click \*\*JSON\*\* and \*\*CSV\*\* downloads.



\---



\## 🧱 Architecture \& Workflow



```text

\[Browser UI (Streamlit)]

&#x20;        │

&#x20;        ├── Retention ───► Risk Rules (HIGH / MEDIUM / LOW) + Filter + Delete

&#x20;        ├── Payout    ───► Base + Deals\*Rate + Bonus Snapshot

&#x20;        ├── Email     ───► Regex Format + Curated Disposable Domain Set

&#x20;        └── Logs      ───► SQLite (churnguard.db) ──► JSON / CSV Export

