#!/usr/bin/env python3
# (same script as before, shortened docstring here)
# Male vs Female plotting script

from __future__ import annotations
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def _promote_first_row_headers(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    first = df.iloc[0]
    new_cols = []
    for orig, sub in zip(df.columns, first):
        sub = str(sub).strip() if pd.notna(sub) else ""
        if sub and sub.lower() not in ("nan", "nat"):
            new_cols.append(sub)
        else:
            new_cols.append(str(orig))
    out = df.iloc[1:].copy()
    out.columns = [str(c).strip() for c in new_cols]
    return out

def _pick_x_col(df: pd.DataFrame, forced=None):
    if forced and forced in df.columns:
        return forced
    for cand in ["As On", "Uploaded On", "Date", "Academic Year"]:
        if cand in df.columns:
            return cand
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            return c
    return df.columns[0]

def _find_male_female_cols(df: pd.DataFrame):
    male, female = None, None
    for c in df.columns:
        lc = str(c).lower()
        if "male" in lc and male is None:
            male = c
        if "female" in lc and female is None:
            female = c
    return male, female

def plot_male_female(input_path, sheet=0, x_col=None, output_path=None, max_points=100_000):
    df = pd.read_excel(input_path, sheet_name=sheet)
    df = _promote_first_row_headers(df)
    df.columns = [str(c).strip() for c in df.columns]
    x = _pick_x_col(df, x_col)
    male_col, female_col = _find_male_female_cols(df)
    if male_col is None or female_col is None:
        raise ValueError("Could not find Male/Female columns.")
    try:
        parsed = pd.to_datetime(df[x], errors="coerce", dayfirst=True, infer_datetime_format=True)
        if parsed.notna().sum() >= len(df) * 0.5:
            df[x] = parsed
    except Exception:
        pass
    df[male_col] = pd.to_numeric(df[male_col], errors="coerce")
    df[female_col] = pd.to_numeric(df[female_col], errors="coerce")
    df = df.dropna(subset=[male_col, female_col], how="all")
    agg = df.groupby(x, dropna=False)[[male_col, female_col]].sum(min_count=1).reset_index()
    if pd.api.types.is_datetime64_any_dtype(agg[x]):
        agg = agg.sort_values(x)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(agg[x].values, agg[male_col].values, label=male_col)
    ax.plot(agg[x].values, agg[female_col].values, label=female_col)
    ax.set_xlabel(str(x)); ax.set_ylabel("Count"); ax.set_title("Male vs Female")
    ax.legend()
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, bbox_inches="tight", dpi=150)
    else:
        plt.show()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--sheet", default=0)
    p.add_argument("--x", dest="x_col", default=None)
    p.add_argument("--output", dest="output_path", default=None)
    p.add_argument("--max-points", type=int, default=100000)
    args = p.parse_args()
    plot_male_female(args.input, args.sheet, args.x_col, args.output_path, args.max_points)

if __name__ == "__main__":
    main()
