# Business Analytics Dashboard

Explore revenue, profit, customer and category trends using a Streamlit dashboard and SQLite queries.

## Quick start
Requires Python 3.11+.
```bash
python -m venv .venv
# Activate .venv for your operating system, then:
python -m pip install -r requirements.txt
streamlit run app.py
```

## Test
```bash
python -m unittest discover -v
```

All bundled data is synthetic. This is a starting-point open-source project;
no real-world deployment or adoption is claimed. AI-assisted implementation;
review the source and tests before relying on results.

## License
MIT (see LICENSE). Contributions welcome; see CONTRIBUTING.md.

## Architecture and usage
CSV upload → schema checks and date filter → in-memory SQLite aggregate queries →
Streamlit KPI panel, monthly trend charts, category chart and report export.
Required fields: order_id, date (YYYY-MM-DD), customer_id, category, revenue, cost.
Each order is one row; currency must be consistent. Profit = revenue − cost.
The dashboard uses local synthetic sample data unless a CSV is uploaded.
