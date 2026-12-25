"""Simple transaction-cleaning ETL for Git practice."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "transactions.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "cleaned_transactions.csv"

REQUIRED_COLUMNS = [
    "transaction_id", "account_id", "customer_id", "transaction_date",
    "transaction_type", "amount", "channel", "status", "branch"
]
VALID_TYPES = {"DEBIT", "CREDIT"}
VALID_STATUSES = {"SUCCESS", "FAILED", "PENDING"}


def load_data(path: Path) -> pd.DataFrame:
    """Load raw transaction data."""
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate, standardize, and deduplicate transaction records."""
    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    cleaned = df[REQUIRED_COLUMNS].copy()
    cleaned["transaction_id"] = cleaned["transaction_id"].astype(str).str.strip()
    cleaned["transaction_type"] = cleaned["transaction_type"].astype(str).str.upper().str.strip()
    cleaned["status"] = cleaned["status"].astype(str).str.upper().str.strip()
    cleaned["channel"] = cleaned["channel"].astype(str).str.upper().str.strip()
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned["transaction_date"] = pd.to_datetime(
        cleaned["transaction_date"], errors="coerce"
    )

    cleaned = cleaned.dropna(subset=[
        "transaction_id", "account_id", "customer_id",
        "transaction_date", "amount"
    ])
    cleaned = cleaned[cleaned["amount"] > 0]
    cleaned = cleaned[cleaned["transaction_type"].isin(VALID_TYPES)]
    cleaned = cleaned[cleaned["status"].isin(VALID_STATUSES)]
    cleaned = cleaned.drop_duplicates(subset=["transaction_id"], keep="first")
    cleaned = cleaned.sort_values(["transaction_date", "transaction_id"])

    cleaned["transaction_date"] = cleaned["transaction_date"].dt.strftime("%Y-%m-%d")
    return cleaned


def main() -> None:
    raw = load_data(INPUT_FILE)
    cleaned = clean_data(raw)
    cleaned.to_csv(OUTPUT_FILE, index=False)
    print(f"Input rows: {len(raw)}")
    print(f"Output rows: {len(cleaned)}")
    print(f"Removed rows: {len(raw) - len(cleaned)}")
    print(f"Cleaned file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
