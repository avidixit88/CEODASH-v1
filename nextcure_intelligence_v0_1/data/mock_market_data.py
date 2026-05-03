"""Mock datasets for Iteration 1/2 UI prototyping.

These are deliberately deterministic so visual audits and future regression
checks are stable. Replace with real market-data adapters in Iteration 3.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from config.tickers import BENCHMARKS, PEER_GROUPS


def build_mock_performance(days: int = 30) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    dates = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=days)
    curves = {
        "NXTC": np.cumsum(rng.normal(0.12, 0.85, len(dates))),
        "XBI": np.cumsum(rng.normal(0.04, 0.45, len(dates))),
        "QQQ": np.cumsum(rng.normal(0.02, 0.30, len(dates))),
    }
    df = pd.DataFrame({"Date": dates})
    for ticker, values in curves.items():
        df[ticker] = values - values[0]
    return df


def build_mock_peer_table() -> pd.DataFrame:
    rows = []
    rng = np.random.default_rng(7)
    for group, tickers in PEER_GROUPS.items():
        for ticker in tickers:
            one_week = rng.normal(1.2, 5.5)
            one_month = one_week + rng.normal(2.0, 8.0)
            signal = "Risk-On" if one_week > 3 else "Neutral" if one_week > -3 else "Pressure"
            rows.append(
                {
                    "Group": group,
                    "Ticker": ticker,
                    "5D %": round(one_week, 2),
                    "30D %": round(one_month, 2),
                    "Read": signal,
                }
            )
    return pd.DataFrame(rows)


def build_mock_kpi_cards() -> list[dict[str, str]]:
    return [
        {"label": "NXTC 30D Relative to XBI", "value": "+6.8%", "tone": "positive"},
        {"label": "Biotech Tape", "value": "Constructive", "tone": "positive"},
        {"label": "Peer Momentum", "value": "Mixed / Improving", "tone": "neutral"},
        {"label": "Capital Window", "value": "Selective", "tone": "neutral"},
    ]


def build_mock_insights() -> list[str]:
    return [
        "NXTC is currently modeled as outperforming XBI over the prototype lookback window, suggesting potential stock-specific interest rather than purely sector-driven movement.",
        "ADC and oncology platform peers show uneven but improving momentum, which supports a selective rather than broad risk-on interpretation.",
        "The early rhythm overlay indicates that biotech strength is clustering around short windows, so timing around catalysts and financing visibility may matter more than broad exposure alone.",
    ]
