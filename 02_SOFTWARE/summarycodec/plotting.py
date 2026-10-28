"""Convenience data-to-object builders for Summary Codec visualization.

The visualization layer intentionally relies on mature data libraries.
Install with: summarycodec[viz].
"""

from __future__ import annotations

from .objects import make


def _pandas():
    try:
        import pandas as pd
        return pd
    except ImportError as e:
        raise RuntimeError(
            'tabular plotting requires optional dependencies; '
            'install "summarycodec[viz]"'
        ) from e


def object_from_dataframe(kind: str, df, *, title: str = "",
                          x: str | None = None, value: str | None = None,
                          group: str | None = None, time: str | None = None,
                          event: str | None = None, row: str | None = None,
                          col: str | None = None,
                          variables: list[str] | None = None,
                          bins: int = 10, rounding: str = "2"):
    pd = _pandas()

    if kind == "histogram":
        if not x:
            raise ValueError("histogram requires x")
        inputs = {"x": df[x].dropna().astype(float).tolist(), "bins": int(bins)}
        return make("histogram", inputs, title=title, rounding=rounding)

    if kind == "mean_sd":
        if not value:
            raise ValueError("mean_sd requires value")
        if group:
            groups = {
                str(name): sub[value].dropna().astype(float).tolist()
                for name, sub in df.groupby(group, dropna=False)
            }
        else:
            groups = {"Overall": df[value].dropna().astype(float).tolist()}
        return make("mean_sd", {"groups": groups}, title=title, rounding=rounding)

    if kind == "survival":
        if not time or not event:
            raise ValueError("survival requires time and event")
        cols = [time, event] + ([group] if group else [])
        work = df[cols].dropna()
        inputs = {
            "time": work[time].astype(float).tolist(),
            "event": work[event].astype(int).tolist(),
        }
        if group:
            inputs["groups"] = work[group].astype(str).tolist()
        return make("survival", inputs, title=title, rounding=rounding)

    if kind == "contingency":
        if not row or not col:
            raise ValueError("contingency requires row and col")
        tab = pd.crosstab(df[row], df[col], dropna=False)
        if tab.shape != (2, 2):
            raise ValueError(
                f"contingency currently requires exactly 2x2 data; got {tab.shape}"
            )
        inputs = {
            "cells": tab.to_numpy(dtype=int).tolist(),
            "row_labels": [str(v) for v in tab.index.tolist()],
            "col_labels": [str(v) for v in tab.columns.tolist()],
        }
        return make("contingency", inputs, title=title, rounding=rounding)

    if kind == "table1":
        vars_ = variables or [c for c in df.columns if c != group]
        specs = []
        for name in vars_:
            if pd.api.types.is_numeric_dtype(df[name]):
                specs.append({
                    "name": name, "kind": "continuous",
                    "summary": "mean_sd", "label": name,
                })
            else:
                specs.append({
                    "name": name, "kind": "categorical", "label": name,
                })
        cols = vars_ + ([group] if group else [])
        clean = df[cols].copy()
        clean = clean.astype(object).where(pd.notnull(clean), None)
        inputs = {
            "records": clean.to_dict(orient="records"),
            "variables": specs,
            "missingness": "exclude",
        }
        if group:
            inputs["group_by"] = group
        return make("table1", inputs, title=title, rounding=rounding)

    raise ValueError(f"unsupported plot kind: {kind}")


def object_from_csv(kind: str, path: str, **kwargs):
    pd = _pandas()
    return object_from_dataframe(kind, pd.read_csv(path), **kwargs)
