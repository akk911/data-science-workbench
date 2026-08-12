"""Model evaluation + reporting helpers.
أدوات تقييم النموذج والتقرير.
"""
from __future__ import annotations
import pandas as pd
from sklearn.metrics import (
    classification_report, roc_auc_score, mean_absolute_error,
    mean_squared_error, r2_score,
)


def classify_report(y_true, y_pred, y_proba=None) -> str:
    out = classification_report(y_true, y_pred)
    if y_proba is not None:
        try:
            out += f"\nROC-AUC / المساحة تحت المنحنى: {roc_auc_score(y_true, y_proba):.3f}\n"
        except Exception:
            pass
    return out


def regression_report(y_true, y_pred) -> dict:
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": mean_squared_error(y_true, y_pred) ** 0.5,
        "R2": r2_score(y_true, y_pred),
    }


def to_markdown_table(df: pd.DataFrame, max_rows: int = 20) -> str:
    """Render a dataframe as a markdown table for reports."""
    return df.head(max_rows).to_markdown(index=False)


def key_findings(items: list[str]) -> str:
    """Format a bilingual bullet list of findings."""
    lines = ["## Key Findings / أبرز النتائج", ""]
    for i in items:
        lines.append(f"- {i}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(regression_report([1, 2, 3], [1.1, 1.9, 3.2]))
