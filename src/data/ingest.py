from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "data.csv"


def load_raw_data():
    """Load the raw predictive maintenance CSV file."""
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_DATA_PATH}\n"
            "Put data.csv inside data/raw/"
        )

    df = pd.read_csv(RAW_DATA_PATH)

    print("Data loaded successfully.")
    print(f"Dataset shape: {df.shape}")

    return df


if __name__ == "__main__":
    df = load_raw_data()

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nColumn names:")
    print(df.columns.tolist())