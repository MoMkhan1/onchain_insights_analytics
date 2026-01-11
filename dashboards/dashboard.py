# ===========================
# On-Chain Analytics Dashboard
# ===========================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sqlite3
from datetime import datetime

# -----------------------------
# 1. Streamlit page setup
# -----------------------------
st.set_page_config(page_title="On-Chain Analytics Dashboard", layout="wide")
st.title("On-Chain Analytics Dashboard")

sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10,5)

# -----------------------------
# 2. File paths
# -----------------------------
current_dir = os.path.dirname(os.path.abspath(__file__))  # dashboard.py location
db_file = os.path.join(current_dir, "../sql/onchain_data.db")
csv_file = os.path.join(current_dir, "../data/transactions.csv")
plot_folder = os.path.join(current_dir, "../plots")
report_folder = os.path.join(current_dir, "../reports")

for folder in [plot_folder, report_folder]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# -----------------------------
# 3. Load transaction data
# -----------------------------
df = None
if os.path.exists(db_file):
    try:
        conn = sqlite3.connect(db_file)
        df = pd.read_sql_query("SELECT * FROM transactions", conn)
        conn.close()
        st.success(f"✅ Data loaded from SQLite database at {db_file}")
    except Exception as e:
        st.warning(f"❌ Failed to load database: {e}")

if df is None:
    if os.path.exists(csv_file):
        df = pd.read_csv(csv_file)
        st.success(f"✅ Data loaded from CSV at {csv_file}")
    else:
        st.warning("❌ SQLite database and CSV not found, creating dummy dataset for testing.")
        n_rows = 1000
        np.random.seed(42)
        df = pd.DataFrame({
            "from": [f"wallet_{i}" for i in np.random.randint(1,201,size=n_rows)],
            "to": [f"wallet_{i}" for i in np.random.randint(1,201,size=n_rows)],
            "value": np.random.randint(1,1000,size=n_rows),
            "gas": np.random.randint(20000,150000,size=n_rows),
            "gasPrice": np.random.randint(50,500,size=n_rows),
            "status": np.ones(n_rows,dtype=int),
            "blockNumber": np.random.randint(1000,2000,size=n_rows),
            "nonce": np.random.randint(0,50,size=n_rows)
        })

# -----------------------------
# 4. Interactive filters
# -----------------------------
st.sidebar.header("Filters")

# Wallet filter
wallet_options = df["from"].unique().tolist()
selected_wallet = st.sidebar.selectbox("Select wallet (From):", ["All"] + wallet_options)

# Value range filter
min_value, max_value = int(df["value"].min()), int(df["value"].max())
value_range = st.sidebar.slider("Transaction Value Range", min_value, max_value, (min_value, max_value))

# Apply filters
filtered_df = df.copy()
if selected_wallet != "All":
    filtered_df = filtered_df[filtered_df["from"] == selected_wallet]
filtered_df = filtered_df[(filtered_df["value"] >= value_range[0]) & (filtered_df["value"] <= value_range[1])]

# -----------------------------
# 5. Display dataset and summary
# -----------------------------
st.subheader("Sample Data")
st.dataframe(filtered_df.head())

st.subheader("Dataset Info")
st.text(str(filtered_df.info()))

st.subheader("Summary Statistics")
st.dataframe(filtered_df.describe())

# -----------------------------
# 6. Key Metrics
# -----------------------------
tvl = filtered_df["value"].sum()
active_wallets = filtered_df["from"].nunique()
wallet_counts = filtered_df["from"].value_counts()
eligible_wallets = wallet_counts[wallet_counts >= 3].count()
participation_rate = (eligible_wallets / active_wallets) * 100 if active_wallets > 0 else 0
top_wallets = filtered_df.groupby("from")["value"].sum().sort_values(ascending=False).head(10)
avg_gas = filtered_df["gas"].mean()

st.subheader("Key Metrics")
st.metric("Total Value Locked (TVL)", tvl)
st.metric("Active Wallets", active_wallets)
st.metric("Participation Rate (%)", f"{participation_rate:.2f}")
st.metric("Average Gas Usage", f"{avg_gas:.2f}")

# -----------------------------
# 7. Charts & Save Figures
# -----------------------------
def save_chart(fig, filename):
    path = os.path.join(plot_folder, filename)
    fig.savefig(path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    return path

# Top 10 Wallets
st.subheader("Top 10 Wallets by TVL")
fig, ax = plt.subplots(figsize=(8,4))
top_wallets.plot(kind="barh", color="green", ax=ax)
ax.set_xlabel("Total Value")
ax.set_ylabel("Wallet")
ax.set_title("Top 10 Wallets by TVL")
st.pyplot(fig)
top_wallets_chart = save_chart(fig, "top_wallets_tvl.png")

# Transaction Value Distribution
st.subheader("Transaction Value Distribution")
fig, ax = plt.subplots(figsize=(8,4))
sns.histplot(filtered_df["value"], bins=30, kde=True, color='skyblue', ax=ax)
st.pyplot(fig)
value_dist_chart = save_chart(fig, "transaction_value_distribution.png")

# Gas Usage Distribution
st.subheader("Gas Usage Distribution")
fig, ax = plt.subplots(figsize=(8,4))
sns.histplot(filtered_df["gas"], bins=30, kde=True, color='orange', ax=ax)
st.pyplot(fig)
gas_chart = save_chart(fig, "gas_usage_distribution.png")

# -----------------------------
# 8. Key Insights
# -----------------------------
st.subheader("Key Insights")
st.write("""
- TVL is concentrated among a few wallets.  
- Active wallet count indicates protocol engagement.  
- Gas usage variability may impact participation.  
- Wallets with multiple transactions are likely eligible for airdrops.  
- Metrics support staking incentives and airdrop strategies.
""")

# -----------------------------
# 9. Generate Excel & PDF Report
# -----------------------------
st.subheader("Generate Report")
if st.button("Generate Report"):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # --- Excel ---
    report_excel = os.path.join(report_folder, f"onchain_report_{timestamp}.xlsx")
    try:
        with pd.ExcelWriter(report_excel, engine="xlsxwriter") as writer:
            filtered_df.to_excel(writer, index=False, sheet_name="Transactions")
        st.success(f"✅ Excel report saved at {report_excel}")
    except ModuleNotFoundError:
        report_csv = os.path.join(report_folder, f"onchain_report_{timestamp}.csv")
        filtered_df.to_csv(report_csv, index=False)
        st.warning(f"⚠️ xlsxwriter not installed. CSV report saved at {report_csv}")

    # --- PDF ---
    try:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # Title page
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, "On-Chain Analytics Report", ln=True, align="C")
        pdf.set_font("Arial", '', 12)
        pdf.ln(5)
        pdf.cell(0, 10, f"Generated on: {timestamp}", ln=True)
        pdf.ln(5)
        pdf.multi_cell(0, 8, f"Total Value Locked: {tvl}\nActive Wallets: {active_wallets}\nParticipation Rate: {participation_rate:.2f}%\nAverage Gas Usage: {avg_gas:.2f}")

        # Charts page
        charts_info = [
            ("Top 10 Wallets by TVL", top_wallets_chart),
            ("Transaction Value Distribution", value_dist_chart),
            ("Gas Usage Distribution", gas_chart)
        ]

        for title, chart_file in charts_info:
            if os.path.exists(chart_file):
                pdf.add_page()
                pdf.set_font("Arial", 'B', 14)
                pdf.multi_cell(0, 10, title)
                pdf.ln(3)
                pdf.image(chart_file, x=10, y=None, w=pdf.w - 2*pdf.l_margin)

        report_pdf = os.path.join(report_folder, f"onchain_report_{timestamp}.pdf")
        pdf.output(report_pdf)
        st.success(f"✅ PDF report saved at {report_pdf}")

    except ModuleNotFoundError:
        st.warning("⚠️ fpdf module not installed. PDF report not generated.")
    except Exception as e:
        st.error(f"❌ Failed to generate PDF report: {e}")
