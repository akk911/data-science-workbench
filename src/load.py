"""Data loading helpers for data-science cases.
أدوات تحميل البيانات لحالات علم البيانات.
"""
from __future__ import annotations
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
import yaml


def load_csv(path: str, **kwargs) -> pd.DataFrame:
    """Load a CSV file."""
    return pd.read_csv(path, **kwargs)


def load_excel(path: str, sheet: str | int = 0, **kwargs) -> pd.DataFrame:
    """Load an Excel sheet (requires openpyxl)."""
    return pd.read_excel(path, sheet_name=sheet, **kwargs)


def load_parquet(path: str, **kwargs) -> pd.DataFrame:
    return pd.read_parquet(path, **kwargs)


def load_sql(query: str, connection_string: str) -> pd.DataFrame:
    """Run a SQL query against any SQLAlchemy-supported DB."""
    engine = create_engine(connection_string)
    return pd.read_sql(query, engine)


def load_config(path: str = "config.yaml") -> dict:
    """Load a YAML case config (paths, target column, etc.)."""
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def summary(df: pd.DataFrame) -> None:
    """Print a quick bilingual summary of a dataframe."""
    print("Shape / الشكل:", df.shape)
    print("\nDtypes / الأنواع:")
    print(df.dtypes)
    print("\nMissing / القيم المفقودة:")
    print(df.isna().sum()[df.isna().sum() > 0])
    print("\nHead / أول الصفوف:")
    print(df.head())


if __name__ == "__main__":
    # smoke test
    df = pd.DataFrame({"a": [1, 2, None], "b": [4, 5, 6]})
    summary(df)
