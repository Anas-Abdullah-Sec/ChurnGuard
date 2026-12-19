import re
import sqlite3
from datetime import datetime
import pandas as pd
import streamlit as st

st.set_page_config(page_title="ChurnGuard", layout="wide")

conn = sqlite3.connect("churnguard.db", check_same_thread=False)
cur = conn.cursor()

cur.execute(
    """
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        days_active INTEGER NOT NULL,
        tasks_done INTEGER NOT NULL,
        sales_count INTEGER NOT NULL,
        risk_level TEXT NOT NULL,
        notes TEXT DEFAULT ''
    )
    """
)
# old db compatibility: add notes column if missing
try:
    cur.execute("ALTER TABLE employees ADD COLUMN notes TEXT DEFAULT ''")
except sqlite3.OperationalError:
    pass

cur.execute(
    """
    CREATE TABLE IF NOT EXISTS audit_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        module TEXT NOT NULL,
        action TEXT NOT NULL,
        details TEXT NOT NULL
    )
    """
)
conn.commit()

# quick list from past signups; update manually as needed
BLOCKED_DOMAINS = {
    "mailinator.com",
    "tempmail.com",
    "10minutemail.com",
    "yopmail.com",
    "guerrillamail.com",
}


def log_action(module, action, details):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    cur.execute(
        "INSERT INTO audit_logs (timestamp, module, action, details) VALUES (?, ?, ?, ?)",
        (now, module, action, details),
    )
    conn.commit()


def calc_risk(days, tasks, sales):
    if days <= 30 and tasks < 40 and sales == 0:
        return "HIGH"
    if tasks < 70:
        return "MEDIUM"
    return "LOW"


st.sidebar.title("ChurnGuard")
st.sidebar.caption("Anas Abdullah · internal ops script")
tab = st.sidebar.radio("View", ["Retention", "Payout", "Email Check", "Logs"])

st.title("ChurnGuard")
st.caption("Small tracker for onboarding drop-off, pay math, and lead checks — Anas Abdullah")

if tab == "Retention":
    with st.form("add_emp", clear_on_submit=True):
        c1, c2, c3, c4 = st.columns([2, 1, 1, 1])
        name = c1.text_input("Name")
        days = c2.number_input("Days", min_value=1, value=15)
        tasks = c3.number_input("Tasks %", min_value=0, max_value=100, value=55)
        sales = c4.number_input("Sales", min_value=0, value=1)
        notes = st.text_input("Note (optional)", placeholder="e.g. struggled with cold calls, follow up tomorrow")
        if st.form_submit_button("Save") and name.strip():
            risk = calc_risk(days, tasks, sales)
            cur.execute(
                "INSERT INTO employees (name, days_active, tasks_done, sales_count, risk_level, notes) VALUES (?, ?, ?, ?, ?, ?)",
                (name.strip(), days, tasks, sales, risk, notes.strip()),
            )
            conn.commit()
            log_action("retention", "add", f"{name.strip()} ({risk})")

    df = pd.read_sql_query(
        "SELECT id, name, days_active, tasks_done, sales_count, risk_level, notes FROM employees ORDER BY id DESC",
        conn,
    )
    if not df.empty:
        # simple filter
        filter_risk = st.selectbox("Filter risk", ["ALL", "HIGH", "MEDIUM", "LOW"])
        shown = df if filter_risk == "ALL" else df[df["risk_level"] == filter_risk]
        st.dataframe(shown, width="stretch", hide_index=True)

        # quick delete row
        with st.expander("Remove a row"):
            del_id = st.number_input("Row ID to delete", min_value=1, step=1)
            if st.button("Delete"):
                cur.execute("DELETE FROM employees WHERE id = ?", (int(del_id),))
                conn.commit()
                log_action("retention", "delete", f"id={int(del_id)}")
                st.rerun()
    else:
        st.write("No rows yet.")

elif tab == "Payout":
    c1, c2, c3 = st.columns(3)
    base = c1.number_input("Base (BDT)", min_value=0, value=10000, step=1000)
    deals = c2.number_input("Deals", min_value=0, value=6)
    per_deal = c3.number_input("Per deal (BDT)", min_value=0, value=2500, step=500)
    target = st.number_input("Bonus target (deals)", min_value=1, value=10)
    bonus = 5000 if deals >= target else 0
    total = base + deals * per_deal + bonus
    st.write(f"Estimated total: **BDT {total:,}** (bonus included: BDT {bonus:,})")
    if st.button("Save note"):
        log_action("payout", "calc", f"total={total}, deals={deals}, target={target}")
        st.write("Logged.")

elif tab == "Email Check":
    addr = st.text_input("Email")
    if st.button("Check"):
        clean = addr.strip().lower()
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", clean):
            st.write("Looks invalid.")
            log_action("email", "invalid", clean)
        else:
            domain = clean.split("@")[1]
            status = "disposable?" if domain in BLOCKED_DOMAINS else "ok"
            st.write(f"{domain} -> {status}")
            log_action("email", status, clean)

elif tab == "Logs":
    logs = pd.read_sql_query("SELECT timestamp, module, action, details FROM audit_logs ORDER BY id DESC", conn)
    st.dataframe(logs, width="stretch", hide_index=True)
    if not logs.empty:
        c1, c2 = st.columns(2)
        c1.download_button("Download JSON", logs.to_json(orient="records", indent=2), "logs.json")
        c2.download_button("Download CSV", logs.to_csv(index=False), "logs.csv")