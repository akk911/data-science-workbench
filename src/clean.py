"""Cleaning + imputation helpers.
أدوات التنظيف والاستكمال.
"""
from __future__ import annotations
import pandas as pd
import numpy as np


def drop_empty_cols(df: pd.DataFrame, threshold: float = 0.9) -> pd.DataFrame:
    """Drop columns that are more than `threshold` empty."""
    return df.dropna(axis=1, thresh=int((1 - threshold) * len(df)))


def fix_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Coerce obvious numeric strings and strip whitespace in object cols."""
    for col in df.select_dtypes(include="object").columns:
        stripped = df[col].astype(str).str.strip()
        coerced = pd.to_numeric(stripped, errors="coerce")
        if coerced.notna().sum() > 0.5 * len(df):
            df[col] = coerced
        else:
            df[col] = stripped
    return df


def impute(df: pd.DataFrame, strategy: dict | None = None) -> pd.DataFrame:
    """Impute numeric with median, categorical with mode by default.
    Override per-column via `strategy={'col': 'mean'|'mode'|'zero'}`.
    """
    strategy = strategy or {}
    for col in df.columns:
        if df[col].isna().sum() == 0:
            continue
        if pd.api.types.is_numeric_dtype(df[col]):
            how = strategy.get(col, "median")
            if how == "mean":
                df[col] = df[col].fillna(df[col].mean())
            elif how == "zero":
                df[col] = df[col].fillna(0)
            else:
                df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna(df[col].mode().iloc[0] if not df[col].mode().empty else "unknown")
    return df


def remove_duplicates(df: pd.DataFrame, subset: list | None = None) -> pd.DataFrame:
    return df.drop_duplicates(subset=subset)


def quick_clean(df: pd.DataFrame) -> pd.DataFrame:
    """One-call pipeline: drop empty cols, fix dtypes, dedupe, impute."""
    return impute(remove_duplicates(fix_dtypes(drop_empty_cols(df))))


if __name__ == "__main__":
    df = pd.DataFrame({"a": [1, 2, None, 2], "b": ["x", "x", None, "y"]})
    print(quick_clean(df))
