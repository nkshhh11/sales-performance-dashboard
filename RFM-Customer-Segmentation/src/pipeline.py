from pathlib import Path
from data_loader import load_transactions
from cleaning import clean_transactions
from rfm import build_rfm

ROOT = Path(__file__).resolve().parents[1]
def run():
    raw = load_transactions(ROOT / "data/raw/demo_transactions.csv")
    clean = clean_transactions(raw)
    rfm = build_rfm(clean)
    (ROOT / "data/processed").mkdir(parents=True, exist_ok=True)
    clean.to_csv(ROOT / "data/processed/clean_transactions.csv", index=False)
    rfm.to_csv(ROOT / "data/processed/customer_rfm.csv", index=False)
    print(f"Raw rows: {len(raw)} | Clean rows: {len(clean)} | Customers: {len(rfm)}")
    print(rfm["Segment"].value_counts().to_string())
if __name__ == "__main__": run()
