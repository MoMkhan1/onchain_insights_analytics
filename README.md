# On-Chain Analytics Dashboard

## Project Overview

The On-Chain Analytics Dashboard is a comprehensive project focused on analyzing blockchain activity for EVM-based networks (Ethereum, Polygon, BNB Chain). The dashboard transforms raw transaction data into actionable insights for decentralized finance (DeFi) protocols, supporting decisions on staking programs, airdrops, and protocol health monitoring.

This project demonstrates end-to-end analytics workflow, from data collection to visualization and interpretation, highlighting wallet activity, transaction trends, gas usage, and Total Value Locked (TVL).

---

## Key Objectives

- Airdrop Analysis: Identify eligible wallets and calculate reward distributions.  
- Staking Insights: Track wallet engagement, TVL, and participation rates.  
- Transaction Monitoring: Analyze wallet activity, transaction volumes, and gas usage.  
- Visual Dashboards: Present interpretable charts for decision-making by DeFi teams.  

---

## Core Concepts

### Blockchain & EVM
- Blockchain: Decentralized ledger recording transactions in blocks.  
- EVM (Ethereum Virtual Machine): Executes smart contracts on Ethereum-compatible chains.  
- Wallet: Unique address storing tokens and interacting with smart contracts.  
- Gas: Fee for executing transactions or smart contracts.  

### Key Metrics
- Total Value Locked (TVL): Sum of staked assets in the protocol.  
  TVL = sum of all staked amounts  
- Participation Rate: Fraction of eligible wallets engaging in staking or campaigns.  
  Participation Rate = (Eligible Wallets / Total Wallets) * 100  
- Active Wallets: Number of wallets interacting with the protocol in a defined period.  
- Transaction Volume & Gas Usage: Total transactions and fees, indicating engagement trends.  
- Airdrop Rewards: Tokens distributed based on wallet eligibility and activity.  

---

## Technical Stack

- Python: pandas, numpy, matplotlib, seaborn for data processing and visualization  
- SQL: Query blockchain datasets (Dune Analytics or CSV exports)  
- Blockchain: Ethereum, Polygon, BNB Chain  
- Dashboarding: Interactive or static plots for metrics interpretation  

---

## Repository Structure

onchain_insights_analytics/
├── data/               # Raw blockchain datasets or exported CSVs
├── notebooks/          # Jupyter notebooks with full analysis
├── dashboards/         # Interactive Streamlit dashboards
├── plots/              # Generated static charts
├── sql/                # SQL queries and SQLite databases
├── reports/            # Generated Excel and PDF reports
├── README.md
└── requirements.txt


---

## Getting Started

### 1. Clone the Repository

git clone https://github.com/MoMKhan1/onchain_insights_analytics.git
cd onchain_insights_analytics

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Run the Jupyter Notebook

jupyter notebook notebooks/onchain_analytics.ipynb

- The notebook handles CSV reading safely, generates metrics, and visualizations.  
- If blockchain data is unavailable, a dummy dataset is automatically created for testing and visualization.

## 4. Run the Dashboard
streamlit run dashboards/dashboard.py


The dashboard is interactive: filter by wallet, transaction value, and other metrics.

Generates key metrics, charts, and summary tables from the blockchain dataset.

If no CSV or SQLite database is found, a dummy dataset is automatically created for testing.

## 5. Generate Reports

Click “Generate Report” in the dashboard to export your data:

Excel (.xlsx): Contains filtered transactions, metrics, and summary statistics.

PDF (.pdf): Includes metrics, charts, and optionally a table summary.

Reports are saved in the reports/ folder with timestamps for easy tracking.

---

## Sample Insights

- TVL is concentrated among a small set of wallets.  
- Active wallet count strongly correlates with protocol engagement.  
- High gas variability affects participation.  
- Wallets with multiple transactions are prioritized for airdrop eligibility.  

These insights support staking incentives, reward programs, and protocol strategy.

---

## Author

Mohammed Moniruzzaman Khan  
PhD Candidate in Mathematics, NOVA School of Science & Technology, Lisbon, Portugal  
Focus: Quantitative Analytics, Computational Finance, Data Modeling & Applied Statistics  

- LinkedIn: https://www.linkedin.com/in/mohammed-moniruzzamankhan/  
- GitHub: https://github.com/MoMKhan1

---

## License

This project is open-source and available under the MIT License.
