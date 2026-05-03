"""Chart builders for the Streamlit UI."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go


def relative_performance_chart(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for ticker in ["NXTC", "XBI", "QQQ"]:
        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df[ticker],
                mode="lines",
                name=ticker,
                line={"width": 3 if ticker == "NXTC" else 2},
            )
        )
    fig.update_layout(
        height=420,
        margin={"l": 20, "r": 20, "t": 30, "b": 20},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,.35)",
        font={"color": "#E2E8F0"},
        legend={"orientation": "h", "y": 1.08, "x": 0},
        yaxis_title="Relative Performance %",
        xaxis_title=None,
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,.08)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,.08)")
    return fig


def peer_bar_chart(peer_df: pd.DataFrame) -> go.Figure:
    view = peer_df.sort_values("5D %", ascending=True).tail(12)
    fig = go.Figure(
        go.Bar(
            x=view["5D %"],
            y=view["Ticker"],
            orientation="h",
            text=view["Read"],
            textposition="auto",
        )
    )
    fig.update_layout(
        height=420,
        margin={"l": 20, "r": 20, "t": 20, "b": 20},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,.35)",
        font={"color": "#E2E8F0"},
        xaxis_title="5D Performance %",
        yaxis_title=None,
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,.08)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,.04)")
    return fig
