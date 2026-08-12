"""Standard visualization library.
مكتبة الرسوم البيانية القياسية.
"""
from __future__ import annotations
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")
PALETTE = "viridis"


def dist(df: pd.DataFrame, col: str, title: str | None = None) -> None:
    """Distribution plot for a numeric column."""
    plt.figure(figsize=(8, 4))
    sns.histplot(df[col].dropna(), kde=True, color="teal")
    plt.title(title or f"Distribution of {col} / توزيع {col}")
    plt.show()


def correlation_heatmap(df: pd.DataFrame, figsize=(10, 8)) -> None:
    num = df.select_dtypes(include="number")
    plt.figure(figsize=figsize)
    sns.heatmap(num.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation / الارتباط")
    plt.show()


def bar(df: pd.DataFrame, x: str, y: str | None = None, top: int = 15) -> None:
    plt.figure(figsize=(10, 5))
    data = df[x].value_counts().head(top) if y is None else df.groupby(x)[y].mean().sort_values(ascending=False).head(top)
    sns.barplot(x=data.index, y=data.values, palette=PALETTE)
    plt.xticks(rotation=45, ha="right")
    plt.title(f"{y or 'count'} by {x}")
    plt.show()


def box_by_group(df: pd.DataFrame, num_col: str, cat_col: str) -> None:
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=df, x=cat_col, y=num_col, palette=PALETTE)
    plt.xticks(rotation=45, ha="right")
    plt.title(f"{num_col} by {cat_col}")
    plt.show()
