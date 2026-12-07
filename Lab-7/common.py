# Lab 07 - Shared helpers: load the dataset and print section headings

from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).with_name("dhaka_road_segments.csv")

pd.set_option("display.max_columns", 30)
pd.set_option("display.width", 200)


def load_dataset() -> pd.DataFrame:
    """Load the UddharNow Dhaka road segments dataset (one row per road segment)."""
    return pd.read_csv(DATA_FILE)


def heading(text: str) -> None:
    print()
    print("=" * 70)
    print(text)
    print("=" * 70)
