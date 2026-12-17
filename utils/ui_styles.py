"""Shared UI styling, KPI cards, page headers, and Plotly theme helpers."""

from __future__ import annotations

import html
import plotly.graph_objects as go
import streamlit as st

# Consistent color palette across all four pages
NAVY_BLUE = "#0F172A"
SIDEBAR_SURFACE = "#1E293B"
ROYAL_BLUE = "#2563EB"
ROYAL_BLUE_LIGHT = "#DBEAFE"
SKY_BLUE = "#0EA5E9"
ORANGE = "#F97316"
TEAL = "#0D9488"
EMERALD = "#10B981"
AMBER = "#F59E0B"
RED = "#EF4444"
SLATE_TEXT = "#475569"
BORDER_COLOR = "#E2E8F0"
CHART_BG = "#F8FAFC"

CATEGORY_COLORS = [
    "#2563EB",
    "#0EA5E9",
    "#10B981",
    "#F59E0B",
    "#6366F1",
]


def inject_custom_css() -> None:
    """Inject modern business dashboard CSS styling into the Streamlit app."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }

        /* Main workspace background */
        .stApp {
            background-color: #F8FAFC;
            color: #0F172A;
        }

        /* Main container spacing */
        .block-container {
            padding-top: 1.75rem;
            padding-bottom: 2.5rem;
            max-width: 1400px;
        }

        /* Dark navy-blue sidebar */
        section[data-testid="stSidebar"] {
            background-color: #0F172A !important;
            border-right: 1px solid #1E293B;
        }

        section[data-testid="stSidebar"] * {
            color: #E2E8F0;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] strong {
            color: #FFFFFF !important;
        }

        /* Sidebar navigation links */
        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
            border-radius: 8px;
            margin: 0.2rem 0.4rem;
            padding: 0.55rem 0.85rem;
            transition: background-color 0.15s ease, color 0.15s ease;
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"]:hover {
            background-color: #1E293B !important;
            color: #FFFFFF !important;
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
            background-color: #2563EB !important;
            color: #FFFFFF !important;
            font-weight: 600;
            box-shadow: 0 2px 8px rgba(37, 99, 235, 0.35);
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] span {
            color: #FFFFFF !important;
            font-weight: 600;
        }

        /* Sidebar file uploader & inputs */
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
            background-color: #1E293B;
            border: 1px dashed #475569;
            border-radius: 8px;
        }

        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] small,
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] span {
            color: #CBD5E1 !important;
        }

        section[data-testid="stSidebar"] button {
            background-color: #1E293B !important;
            color: #FFFFFF !important;
            border: 1px solid #334155 !important;
        }

        section[data-testid="stSidebar"] button:hover {
            background-color: #2563EB !important;
            border-color: #2563EB !important;
        }

        /* Sidebar brand box */
        .sidebar-brand {
            padding: 0.75rem 0.9rem 0.9rem 0.9rem;
            margin-bottom: 0.75rem;
            border-bottom: 1px solid #1E293B;
        }
        .sidebar-brand-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #FFFFFF;
            letter-spacing: -0.01em;
            margin: 0;
        }
        .sidebar-brand-sub {
            font-size: 0.78rem;
            color: #94A3B8 !important;
            margin-top: 0.25rem;
        }

        /* Page header */
        .page-header {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 5px solid #2563EB;
            border-radius: 12px;
            padding: 1.15rem 1.4rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
        }
        .page-title {
            font-size: 1.65rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0;
            line-height: 1.25;
        }
        .page-desc {
            font-size: 0.95rem;
            color: #475569;
            margin: 0.35rem 0 0 0;
        }

        /* KPI cards */
        .kpi-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-top: 3px solid #2563EB;
            border-radius: 12px;
            padding: 1rem 1.1rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
            height: 100%;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }
        .kpi-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 14px rgba(15, 23, 42, 0.08);
        }
        .kpi-label {
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #64748B;
            margin-bottom: 0.35rem;
        }
        .kpi-value {
            font-size: 1.55rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.2;
            word-break: break-word;
        }
        .kpi-subtext {
            font-size: 0.78rem;
            color: #64748B;
            margin-top: 0.35rem;
        }

        /* Section cards / insight cards */
        .section-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #0F172A;
            margin: 1.25rem 0 0.65rem 0;
            padding-bottom: 0.35rem;
            border-bottom: 2px solid #E2E8F0;
        }

        .insight-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #2563EB;
            border-radius: 10px;
            padding: 0.95rem 1.1rem;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04);
            height: 100%;
        }
        .insight-label {
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #2563EB;
            margin-bottom: 0.3rem;
        }
        .insight-value {
            font-size: 1.12rem;
            font-weight: 700;
            color: #0F172A;
            margin-bottom: 0.25rem;
        }
        .insight-detail {
            font-size: 0.85rem;
            color: #475569;
            line-height: 1.45;
        }

        /* Hypothesis / statistical test result card */
        .stat-result-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 1.05rem 1.2rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
            margin-top: 0.5rem;
        }
        .badge-sig {
            display: inline-block;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            background-color: #DCFCE7;
            color: #166534;
        }
        .badge-nonsig {
            display: inline-block;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            background-color: #FEF3C7;
            color: #92400E;
        }

        /* Primary buttons */
        .stButton > button[kind="primary"] {
            background-color: #2563EB;
            border-color: #2563EB;
            color: #FFFFFF;
            font-weight: 600;
            border-radius: 8px;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #1D4ED8;
            border-color: #1D4ED8;
        }

        /* Interactive table row buttons (no side checkboxes) */
        [class*="st-key-row_tbl_"] [data-testid="stVerticalBlock"] {
            gap: 0.25rem !important;
        }
        [class*="st-key-row_tbl_"] .stButton > button {
            justify-content: flex-start !important;
            text-align: left !important;
            border-radius: 6px !important;
            padding: 0.42rem 0.75rem !important;
            font-size: 0.87rem !important;
            border: 1px solid #E2E8F0 !important;
            background-color: #FFFFFF !important;
            color: #0F172A !important;
            box-shadow: none !important;
            transition: background-color 0.12s ease, border-color 0.12s ease;
        }
        [class*="st-key-row_tbl_"] .stButton > button:hover {
            background-color: #EFF6FF !important;
            border-color: #93C5FD !important;
            color: #1E3A8A !important;
        }
        [class*="st-key-row_tbl_"] .stButton > button[kind="primary"] {
            background-color: #2563EB !important;
            border-color: #2563EB !important;
            color: #FFFFFF !important;
        }
        [class*="st-key-row_tbl_"] .stButton > button[kind="primary"] p {
            color: #FFFFFF !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, description: str) -> None:
    """Render a consistent header card with title and short description."""
    safe_title = html.escape(title)
    safe_desc = html.escape(description)
    st.markdown(
        f"""
        <div class="page-header">
            <h1 class="page-title">{safe_title}</h1>
            <p class="page-desc">{safe_desc}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: str,
    subtext: str = "",
    accent_color: str = ROYAL_BLUE,
) -> None:
    """Render a rounded KPI card with subtle shadow and optional subtext."""
    safe_label = html.escape(label)
    safe_value = html.escape(value)
    safe_sub = html.escape(subtext)
    sub_html = f'<div class="kpi-subtext">{safe_sub}</div>' if safe_sub else ""
    st.markdown(
        f"""
        <div class="kpi-card" style="border-top-color: {accent_color};">
            <div class="kpi-label">{safe_label}</div>
            <div class="kpi-value">{safe_value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_insight_card(
    label: str,
    value: str,
    detail: str,
    accent_color: str = ROYAL_BLUE,
) -> None:
    """Render a styled business insight card."""
    safe_label = html.escape(label)
    safe_value = html.escape(value)
    safe_detail = html.escape(detail)
    st.markdown(
        f"""
        <div class="insight-card" style="border-left-color: {accent_color};">
            <div class="insight-label" style="color: {accent_color};">{safe_label}</div>
            <div class="insight-value">{safe_value}</div>
            <div class="insight-detail">{safe_detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def apply_plotly_theme(fig: go.Figure, height: int = 380) -> go.Figure:
    """Apply consistent business analytics styling and light-grey background to Plotly figures."""
    fig.update_layout(
        font=dict(family="Inter, sans-serif", color="#0F172A", size=12),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#F1F5F9",
        height=height,
        margin=dict(l=45, r=25, t=55, b=45),
        title=dict(font=dict(size=15, color="#0F172A"), x=0.01, xanchor="left"),
        legend=dict(
            bgcolor="rgba(255,255,255,0.85)",
            bordercolor="#E2E8F0",
            borderwidth=1,
            font=dict(size=11),
        ),
        hoverlabel=dict(bgcolor="#0F172A", font_color="#FFFFFF", font_size=12),
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False,
        linecolor="#CBD5E1",
        tickfont=dict(size=11, color="#334155"),
        title_font=dict(size=12, color="#1E293B"),
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False,
        linecolor="#CBD5E1",
        tickfont=dict(size=11, color="#334155"),
        title_font=dict(size=12, color="#1E293B"),
    )
    return fig


def get_selected_rows(state_key: str) -> list[int]:
    """Return selected row indices from a Streamlit interactive dataframe widget."""
    state = st.session_state.get(state_key)
    if state is None:
        return []
    selection = getattr(state, "selection", None)
    if selection is None and isinstance(state, dict):
        selection = state.get("selection")
    if selection is None:
        return []
    rows = getattr(selection, "rows", None)
    if rows is None and isinstance(selection, dict):
        rows = selection.get("rows", [])
    return list(rows) if rows else []
