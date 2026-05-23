"""
ui/styles.py — All custom CSS / font injection for the LENS Streamlit app.

Moving CSS out of app.py keeps the main file clean and makes the design
system easy to maintain independently.
"""

from __future__ import annotations

import streamlit as st

# ── Google Fonts link tag ─────────────────────────────────────────────────────
_FONT_LINK = (
    '<link href="https://fonts.googleapis.com/css2?'
    'family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" '
    'rel="stylesheet">'
)

LIGHT_THEME = """
:root {
    --bg-app: #F8FAFC;
    --bg-sidebar: #FFFFFF;
    --border-sidebar: rgba(124, 111, 255, 0.12);
    --bg-card: #FFFFFF;
    --border-card: rgba(124, 111, 255, 0.12);
    --border-top-card: rgba(124, 111, 255, 0.6);
    --text-main: #0F172A;
    --text-muted: #475569;
    --text-sidebar-label: #1E293B;
    --bg-input: #FFFFFF;
    --border-input: rgba(124, 111, 255, 0.2);
    --text-input: #0F172A;
    --bg-btn-sec: rgba(124, 111, 255, 0.06);
    --text-btn-sec: #7C6FFF;
    --border-btn-sec: rgba(124, 111, 255, 0.2);
    --bg-tx-box: #F8FAFC;
    --text-tx-box: #334155;
    --bg-user-bubble: rgba(0, 216, 255, 0.06);
    --border-user-bubble: rgba(0, 216, 255, 0.15);
    --bg-bot-bubble: rgba(124, 111, 255, 0.07);
    --border-bot-bubble: rgba(124, 111, 255, 0.15);
    --bg-await-card: #FFFFFF;
    --border-await-card: rgba(124, 111, 255, 0.2);
    --bg-tag-indigo: rgba(124, 111, 255, 0.08);
    --text-tag-indigo: #7C6FFF;
    --border-tag-indigo: rgba(124, 111, 255, 0.2);
    --bg-tag-cyan: rgba(0, 216, 255, 0.06);
    --text-tag-cyan: #008EA6;
    --border-tag-cyan: rgba(0, 216, 255, 0.18);
    --bg-tag-dim: rgba(0, 0, 0, 0.04);
    --text-tag-dim: #64748B;
    --border-tag-dim: rgba(0, 0, 0, 0.08);
    --text-hero-title: #0F172A;
    --text-hero-meta: #475569;
    --scrollbar-thumb: rgba(124, 111, 255, 0.2);
    --scrollbar-thumb-hover: #5A4EFA;
    --bg-slider: rgba(0, 0, 0, 0.01);
    --border-slider: rgba(124, 111, 255, 0.12);
    --slider-track: rgba(0, 0, 0, 0.06);
    --slider-thumb-bg: #FFFFFF;
    --bg-popover: #FFFFFF;
    --text-popover: #0F172A;
    --bg-alert: rgba(124, 111, 255, 0.06);
    --border-alert: rgba(124, 111, 255, 0.15);
    --text-alert: #0F172A;
    --bg-form: #FFFFFF;
    --border-form: rgba(124, 111, 255, 0.12);
    --text-glow-shadow: rgba(124, 111, 255, 0.25);
    --wordmark-color: #7C6FFF;
    --wordmark-sub-color: rgba(124, 111, 255, 0.75);
    --brand-cyan: #008EA6;
    --chat-user-label: #008EA6;
    --chat-bot-label: #7C6FFF;
    --step-row-active-bg: rgba(124, 111, 255, 0.1);
    --step-row-active-text: #7C6FFF;
    --dot-pending-bg: rgba(124, 111, 255, 0.15);
    --slider-glow: rgba(124, 111, 255, 0.25);
    --slider-glow-hover: rgba(124, 111, 255, 0.45);
    --sidebar-toggle-color: #000000;
}
"""

DARK_THEME = """
:root {
    --bg-app: #090E1A;
    --bg-sidebar: #0D1526;
    --border-sidebar: rgba(124, 111, 255, 0.15);
    --bg-card: #0D1526;
    --border-card: rgba(124, 111, 255, 0.18);
    --border-top-card: rgba(124, 111, 255, 0.5);
    --text-main: #E8F4FD;
    --text-muted: #7FAFD4;
    --text-sidebar-label: #B8D4EE;
    --bg-input: rgba(255, 255, 255, 0.05);
    --border-input: rgba(124, 111, 255, 0.22);
    --text-input: #E8F4FD;
    --bg-btn-sec: rgba(124, 111, 255, 0.1);
    --text-btn-sec: #A99BFF;
    --border-btn-sec: rgba(124, 111, 255, 0.25);
    --bg-tx-box: #111C30;
    --text-tx-box: #7FAFD4;
    --bg-user-bubble: rgba(0, 216, 255, 0.09);
    --border-user-bubble: rgba(0, 216, 255, 0.2);
    --bg-bot-bubble: rgba(124, 111, 255, 0.1);
    --border-bot-bubble: rgba(124, 111, 255, 0.2);
    --bg-await-card: #0D1526;
    --border-await-card: rgba(124, 111, 255, 0.3);
    --bg-tag-indigo: rgba(124, 111, 255, 0.14);
    --text-tag-indigo: #A99BFF;
    --border-tag-indigo: rgba(124, 111, 255, 0.28);
    --bg-tag-cyan: rgba(0, 216, 255, 0.1);
    --text-tag-cyan: #00D8FF;
    --border-tag-cyan: rgba(0, 216, 255, 0.25);
    --bg-tag-dim: rgba(255, 255, 255, 0.06);
    --text-tag-dim: #7FAFD4;
    --border-tag-dim: rgba(184, 212, 238, 0.15);
    --text-hero-title: #E8F4FD;
    --text-hero-meta: #7FAFD4;
    --scrollbar-thumb: rgba(124, 111, 255, 0.3);
    --scrollbar-thumb-hover: #7C6FFF;
    --bg-slider: rgba(255, 255, 255, 0.02);
    --border-slider: rgba(124, 111, 255, 0.15);
    --slider-track: rgba(255, 255, 255, 0.08);
    --slider-thumb-bg: #090E1A;
    --bg-popover: #0D1526;
    --text-popover: #E8F4FD;
    --bg-alert: rgba(124, 111, 255, 0.12);
    --border-alert: rgba(124, 111, 255, 0.3);
    --text-alert: #E8F4FD;
    --bg-form: #0D1526;
    --border-form: rgba(124, 111, 255, 0.2);
    --text-glow-shadow: rgba(0, 216, 255, 0.35);
    --wordmark-color: #00D8FF;
    --wordmark-sub-color: rgba(0, 216, 255, 0.45);
    --brand-cyan: #00D8FF;
    --chat-user-label: #00D8FF;
    --chat-bot-label: #A99BFF;
    --step-row-active-bg: rgba(124, 111, 255, 0.14);
    --step-row-active-text: #E8F4FD;
    --dot-pending-bg: rgba(184, 212, 238, 0.18);
    --slider-glow: rgba(0, 216, 255, 0.45);
    --slider-glow-hover: rgba(0, 216, 255, 0.75);
    --sidebar-toggle-color: #A99BFF;
}
"""

_CSS_TEMPLATE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;500;600;700;800&family=Poppins:wght@400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

/* ── ICON FONT SAFEGUARD ── */
.material-symbols-rounded,
[class*="material-symbols"],
[class*="material-icons"],
.stIcon,
.stIcon *,
[data-testid*="Icon"],
[data-testid*="icon"],
summary *,
button svg,
span:empty {{
    font-family: "Material Symbols Rounded", "Material Icons", sans-serif !important;
}}

/* ── Global overrides ── */
html, body, .stApp {{ 
    background: var(--bg-app) !important; 
    color: var(--text-main) !important;
}}

/* Global labels and widget text contrast */
label,
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] span,
[data-testid="stCheckbox"] label span,
.stCheckbox span {{
    color: var(--text-main) !important;
}}

/* Apply custom font ONLY to actual text elements, strictly avoiding Streamlit UI controls */
h1, h2, h3, h4, h5, h6,
.stMarkdown, .stMarkdown p, li, a, .stAlert,
[data-testid="stMarkdownContainer"] {{
    font-family: 'Nunito', -apple-system, BlinkMacSystemFont, sans-serif !important;
}}

/* ── Palette ── */
@keyframes barSlide {{
    0%   {{ background-position: 0% 50%; }}
    100% {{ background-position: 300% 50%; }}
}}
@keyframes fadeDown {{
    from {{ opacity: 0; transform: translateY(-12px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(12px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to   {{ opacity: 1; }}
}}
@keyframes expandW {{
    from {{ transform: scaleX(0); }}
    to   {{ transform: scaleX(1); }}
}}
@keyframes pulse {{
    0%, 100% {{ opacity: 1;    box-shadow: 0 0 0 3px rgba(124,111,255,0.28); }}
    50%      {{ opacity: 0.4; box-shadow: 0 0 0 7px rgba(124,111,255,0.06); }}
}}
@keyframes glow {{
    0%, 100% {{ text-shadow: 0 0 18px var(--text-glow-shadow); }}
    50%      {{ text-shadow: 0 0 32px var(--text-glow-shadow); }}
}}

/* ── Global overrides ── */
html, body {{ background: var(--bg-app) !important; }}
.stApp     {{ background: var(--bg-app) !important; }}

.main .block-container {{
    background: var(--bg-app) !important;
    padding-top: 2.5rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 100% !important;
}}

/* animated top stripe */
.stApp::before {{
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #7C6FFF, var(--brand-cyan), #A99BFF, var(--brand-cyan), #7C6FFF);
    background-size: 300% 100%;
    animation: barSlide 4s linear infinite;
    z-index: 99999;
}}

/* ── Sidebar ── */
[data-testid="stSidebar"] {{
    background: var(--bg-sidebar) !important;
    border-right: 1px solid var(--border-sidebar) !important;
}}
[data-testid="stSidebar"] > div:first-child {{ padding-top: 2rem !important; }}
[data-testid="stSidebar"] label {{
    font-family: 'Poppins', sans-serif !important;
    color: var(--text-sidebar-label) !important;
}}
.stTextInput input {{
    background: var(--bg-input) !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    color: var(--text-input) !important;
    -webkit-text-fill-color: var(--text-input) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 0.9rem !important;
}}
.stTextInput input::placeholder {{
    color: var(--text-muted) !important;
    -webkit-text-fill-color: var(--text-muted) !important;
}}
.stTextInput input:focus {{
    border-color: #7C6FFF !important;
    background: var(--bg-input) !important;
    box-shadow: 0 0 0 3px rgba(124,111,255,0.25) !important;
    outline: none !important;
}}
/* Style selectboxes globally */
[data-baseweb="select"] > div {{
    background: var(--bg-input) !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    color: var(--text-input) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.9rem !important;
}}
[data-baseweb="select"] span:not([class*="material"]) {{ 
    color: var(--text-input) !important; 
}}
[data-baseweb="select"] svg {{
    fill: var(--text-input) !important;
    color: var(--text-input) !important;
}}

/* Force custom styling on selectbox popovers/dropdown options */
div[role="listbox"], 
[data-baseweb="popover"], 
[data-baseweb="popover"] li,
div[role="option"] {{
    background-color: var(--bg-popover) !important;
    color: var(--text-popover) !important;
}}
div[role="listbox"] *, 
[data-baseweb="popover"] * {{
    color: var(--text-popover) !important;
}}
div[role="option"]:hover,
[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] li[aria-selected="true"] {{
    background-color: var(--bg-btn-sec) !important;
    color: var(--text-main) !important;
}}

/* Progress bar track styling */
[data-testid="stProgress"] > div > div {{
    background-color: var(--bg-input) !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 4px !important;
}}

/* ── Buttons ── */
.stButton > button,
.stDownloadButton > button {{
    background: #7C6FFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Poppins', sans-serif !important;
    padding: 0.65rem 1.4rem !important;
    transition: background 0.18s, transform 0.14s, box-shadow 0.18s !important;
    text-transform: uppercase !important;
    width: 100% !important;
}}
.stButton > button,
.stButton > button *,
.stDownloadButton > button,
.stDownloadButton > button * {{
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    margin: 0 !important;
}}
.stButton > button:hover,
.stDownloadButton > button:hover {{
    background: #9C91FF !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 22px rgba(124,111,255,0.4) !important;
}}
.stButton > button:active,
.stDownloadButton > button:active {{ transform: translateY(0) !important; }}

.stButton > button[kind="secondary"],
.stButton > button[data-testid="baseButton-secondary"],
.stButton > button[data-testid="baseButton-secondaryFormSubmit"] {{
    background: var(--bg-btn-sec) !important;
    border: 1px solid var(--border-btn-sec) !important;
    box-shadow: none !important;
}}
.stButton > button[kind="secondary"],
.stButton > button[data-testid="baseButton-secondary"],
.stButton > button[data-testid="baseButton-secondaryFormSubmit"],
.stButton > button[kind="secondary"] *,
.stButton > button[data-testid="baseButton-secondary"] *,
.stButton > button[data-testid="baseButton-secondaryFormSubmit"] * {{
    color: var(--text-btn-sec) !important;
    -webkit-text-fill-color: var(--text-btn-sec) !important;
    font-size: 0.88rem !important;
}}
.stButton > button[kind="secondary"]:hover,
.stButton > button[data-testid="baseButton-secondary"]:hover,
.stButton > button[data-testid="baseButton-secondaryFormSubmit"]:hover {{
    background: var(--bg-btn-sec) !important;
    opacity: 0.95;
    color: var(--text-main) !important;
    -webkit-text-fill-color: var(--text-main) !important;
    transform: none !important;
    box-shadow: none !important;
}}
.stButton > button[kind="secondary"]:hover *,
.stButton > button[data-testid="baseButton-secondary"]:hover *,
.stButton > button[data-testid="baseButton-secondaryFormSubmit"]:hover * {{
    color: var(--text-main) !important;
    -webkit-text-fill-color: var(--text-main) !important;
}}

/* ── Main text ── */
.stMarkdown p, [data-testid="stMarkdownContainer"] p {{
    color: var(--text-main) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 400 !important;
    line-height: 1.8 !important;
}}

/* ── Expander ── */
[data-testid="stExpander"] {{
    background: var(--bg-card) !important;
    border: 1px solid var(--border-card) !important;
    border-radius: 12px !important;
}}
[data-testid="stExpander"]:hover {{
    border-color: rgba(124,111,255,0.38) !important;
    box-shadow: 0 3px 18px rgba(124,111,255,0.1) !important;
}}
[data-testid="stExpander"] summary {{
    color: var(--text-muted) !important;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    padding: 0.75rem 1rem !important;
}}
[data-testid="stExpander"] summary:hover {{ color: var(--text-main) !important; }}

/* ── Alert ── */
.stAlert {{
    border-radius: 10px !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.9rem !important;
    background: var(--bg-alert) !important;
    border-color: var(--border-alert) !important;
    color: var(--text-alert) !important;
}}
.stAlert * {{
    color: var(--text-alert) !important;
}}

/* ── Progress & spinner ── */
.stProgress > div > div > div {{ background: #7C6FFF !important; }}
.stSpinner > div {{ border-top-color: #7C6FFF !important; }}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 4px; height: 4px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: var(--scrollbar-thumb); border-radius: 2px; }}
::-webkit-scrollbar-thumb:hover {{ background: var(--scrollbar-thumb-hover); }}

hr {{ border: none !important; border-top: 1px solid var(--border-card) !important; margin: 1.5rem 0 !important; }}

/* ════════════════════════════════
   CUSTOM COMPONENT CLASSES
   ════════════════════════════════ */

.wordmark {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 2.6rem;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: var(--wordmark-color);
    line-height: 1;
    display: block;
    animation: fadeDown 0.6s ease both, glow 3s ease-in-out infinite;
}}
.wm-sub {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.6rem;
    letter-spacing: 0.32em;
    text-transform: uppercase;
    color: var(--wordmark-sub-color);
    margin-top: 0.35rem;
    display: block;
    font-weight: 500;
    animation: fadeDown 0.6s 0.1s ease both;
}}
.wm-rule {{
    height: 1px;
    background: linear-gradient(90deg, rgba(124,111,255,0.7), transparent);
    margin: 1rem 0 0.6rem;
    transform-origin: left;
    animation: expandW 0.8s 0.25s ease both;
}}

.pipe-hdr {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.6rem;
    letter-spacing: 0.26em;
    text-transform: uppercase;
    color: var(--text-muted);
    padding-bottom: 0.5rem;
    border-bottom: 1px solid var(--border-card);
    margin-bottom: 0.4rem;
    font-weight: 600;
}}
.step-row {{
    display: flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.42rem 0.55rem;
    border-radius: 8px;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--text-muted);
    margin-bottom: 1px;
    transition: background 0.25s, color 0.25s;
}}
.step-row.active-row {{ background: var(--step-row-active-bg); color: var(--step-row-active-text); }}
.step-row.done-row   {{ color: var(--brand-cyan); }}
.step-row.failed-row {{ color: #FF6B8A; }}
.step-dot {{
    width: 7px; height: 7px;
    border-radius: 50%;
    flex-shrink: 0;
    transition: background 0.25s;
}}
.dot-active  {{ background: #7C6FFF; animation: pulse 1.5s ease-in-out infinite; }}
.dot-done    {{ background: var(--brand-cyan); }}
.dot-pending {{ background: var(--dot-pending-bg); }}
.dot-failed  {{ background: #FF6B8A; }}

.hero-wrap {{
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 1.2rem;
    padding-bottom: 1.4rem;
    border-bottom: 1px solid var(--border-card);
    margin-bottom: 1.6rem;
    animation: fadeDown 0.55s ease both;
    flex-wrap: wrap;
}}
.hero-title {{
    font-family: 'Poppins', sans-serif !important;
    font-size: clamp(2.6rem, 5vw, 4.6rem);
    font-weight: 800;
    line-height: 0.95;
    letter-spacing: -0.01em;
    color: var(--text-hero-title);
    margin: 0;
}}
.hero-title span {{ color: #7C6FFF; }}
.hero-meta {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.7rem;
    color: var(--text-hero-meta);
    letter-spacing: 0.2em;
    text-transform: uppercase;
    line-height: 2.6;
    border-left: 2px solid #7C6FFF;
    padding-left: 0.85rem;
    font-weight: 500;
}}

.tag {{
    display: inline-block;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0.22rem 0.65rem;
    border-radius: 20px;
    margin-right: 0.35rem;
}}
.tag-indigo {{ background: var(--bg-tag-indigo); color: var(--text-tag-indigo); border: 1px solid var(--border-tag-indigo); }}
.tag-cyan   {{ background: var(--bg-tag-cyan);    color: var(--text-tag-cyan); border: 1px solid var(--border-tag-cyan); }}
.tag-dim    {{ background: var(--bg-tag-dim);  color: var(--text-tag-dim); border: 1px solid var(--border-tag-dim); }}

.title-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-top: 2px solid #7C6FFF;
    border-radius: 14px;
    padding: 1.3rem 1.6rem 1.1rem;
    margin-bottom: 1.2rem;
    position: relative;
    animation: fadeUp 0.5s ease both;
}}
.title-card::after {{
    content: 'SESSION';
    position: absolute;
    top: 1rem; right: 1.3rem;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.58rem;
    letter-spacing: 0.3em;
    color: rgba(124,111,255,0.4);
    font-weight: 600;
}}
.tc-lbl {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.62rem;
    letter-spacing: 0.24em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.45rem;
    font-weight: 600;
}}
.tc-val {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--text-main);
    line-height: 1.2;
}}

.card {{
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-top: var(--border-top-card);
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s, box-shadow 0.2s, transform 0.18s;
    animation: fadeUp 0.5s ease both;
}}
.card:hover {{
    border-color: rgba(124,111,255,0.4);
    box-shadow: 0 4px 22px rgba(124,111,255,0.12);
    transform: translateY(-2px);
}}
.card-label {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.62rem;
    letter-spacing: 0.24em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.7rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-weight: 600;
}}
.card-label::before {{
    content: '';
    display: inline-block;
    width: 12px; height: 2px;
    background: #7C6FFF;
    border-radius: 2px;
}}
.card-body {{
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.97rem;
    line-height: 1.8;
    color: var(--text-main);
    font-weight: 400;
}}

.tx-box {{
    background: var(--bg-tx-box);
    border: 1px solid var(--border-card);
    border-radius: 8px;
    padding: 1rem;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.82rem;
    line-height: 1.85;
    max-height: 260px;
    overflow-y: auto;
    color: var(--text-tx-box);
    white-space: pre-wrap;
    word-break: break-word;
}}

.notif {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    background: rgba(124,111,255,0.1);
    border: 1px solid rgba(124,111,255,0.28);
    border-radius: 10px;
    padding: 0.7rem 1rem;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.8rem;
    font-weight: 500;
    color: #A99BFF;
    margin-bottom: 0.5rem;
    animation: fadeDown 0.4s ease both;
}}
.notif-dot {{
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #7C6FFF;
    flex-shrink: 0;
    animation: pulse 1.5s ease-in-out infinite;
}}

.chat-section-title {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 1.8rem;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: var(--text-main);
    margin-bottom: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.8rem;
    animation: fadeUp 0.5s ease both;
}}
.chat-section-title::after {{
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border-card);
}}

.chat-wrap {{
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 14px;
    padding: 1rem 1.1rem;
    max-height: 400px;
    overflow-y: auto;
    margin-bottom: 0.75rem;
}}
.msg {{
    margin-bottom: 0.75rem;
    display: flex;
    flex-direction: column;
    animation: fadeUp 0.3s ease both;
}}
.msg-label {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 0.28rem;
}}
.user-label {{ color: var(--chat-user-label);  align-self: flex-end; }}
.bot-label  {{ color: var(--chat-bot-label); align-self: flex-start; }}
.msg-bubble {{
    display: inline-block;
    padding: 0.65rem 1rem;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.95rem;
    line-height: 1.7;
    max-width: 86%;
    font-weight: 500;
}}
.user-bubble {{
    background: var(--bg-user-bubble);
    border: 1px solid var(--border-user-bubble);
    align-self: flex-end;
    color: var(--text-main);
    border-radius: 14px 14px 4px 14px;
}}
.bot-bubble {{
    background: var(--bg-bot-bubble);
    border: 1px solid var(--border-bot-bubble);
    align-self: flex-start;
    color: var(--text-main);
    border-radius: 14px 14px 14px 4px;
}}

.await-card {{
    background: var(--bg-await-card);
    border: 1px dashed var(--border-await-card);
    border-radius: 14px;
    padding: 2.5rem 2rem;
    text-align: center;
    margin-bottom: 0.75rem;
}}
.await-label {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 1.3rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    color: rgba(124,111,255,0.4);
    margin-bottom: 0.45rem;
}}
.await-body {{
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.95rem;
    color: var(--text-muted);
    font-weight: 400;
}}

.empty-state {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 5rem 2rem;
    text-align: center;
    animation: fadeIn 0.6s ease both;
}}
.empty-glyph {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 6rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    color: rgba(124,111,255,0.25);
    line-height: 1;
    margin-bottom: 1.2rem;
}}
.empty-title {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 2rem;
    font-weight: 700;
    color: var(--text-muted);
    margin-bottom: 0.5rem;
}}
.empty-body {{
    font-family: 'Nunito', sans-serif !important;
    font-size: 1rem;
    color: var(--text-muted);
    max-width: 370px;
    line-height: 1.75;
    font-weight: 400;
}}

/* ── Hide only unwanted Streamlit chrome — do NOT touch the header element ── */
#MainMenu                        {{ display: none !important; }}
footer                           {{ display: none !important; }}
[data-testid="stDecoration"]     {{ display: none !important; }}
[data-testid="stDeployButton"]   {{ display: none !important; }}
.stDeployButton                  {{ display: none !important; }}

/* Style the header bar to match the theme instead of hiding it */
header[data-testid="stHeader"] {{
    background: var(--bg-app) !important;
    border-bottom: 1px solid var(--border-sidebar) !important;
    box-shadow: none !important;
}}

/* Style the sidebar toggle button to match the brand theme (both collapse and expand) */
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"],
button[data-testid="stSidebarCollapseButton"],
button[data-testid="collapsedControl"],
header[data-testid="stHeader"] button,
[data-testid="stHeader"] button {{
    opacity: 1 !important;
}}

[data-testid="stSidebarCollapseButton"] *,
[data-testid="collapsedControl"] *,
header[data-testid="stHeader"] button *,
[data-testid="stHeader"] button * {{
    color: var(--sidebar-toggle-color) !important;
    fill: var(--sidebar-toggle-color) !important;
    stroke: var(--sidebar-toggle-color) !important;
    opacity: 1 !important;
}}

[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapseButton"] > button,
[data-testid="collapsedControl"] button,
[data-testid="collapsedControl"] > button,
button[data-testid="stSidebarCollapseButton"],
button[data-testid="collapsedControl"],
header[data-testid="stHeader"] button,
[data-testid="stHeader"] button {{
    background: transparent !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 8px !important;
    color: var(--sidebar-toggle-color) !important;
    opacity: 1 !important;
}}

[data-testid="stSidebarCollapseButton"]:hover,
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="collapsedControl"]:hover,
[data-testid="collapsedControl"] button:hover,
button[data-testid="stSidebarCollapseButton"]:hover,
button[data-testid="collapsedControl"]:hover,
header[data-testid="stHeader"] button:hover,
[data-testid="stHeader"] button:hover {{
    background: var(--bg-btn-sec) !important;
    border-color: var(--sidebar-toggle-color) !important;
}}

[data-testid="stSidebarCollapseButton"]:hover *,
[data-testid="collapsedControl"]:hover *,
header[data-testid="stHeader"] button:hover *,
[data-testid="stHeader"] button:hover * {{
    color: var(--sidebar-toggle-color) !important;
    fill: var(--sidebar-toggle-color) !important;
    stroke: var(--sidebar-toggle-color) !important;
}}
/* Keep the top animated stripe visible */
.stApp::before {{
    display: block !important;
}}

[data-testid="stSlider"], .stSlider {{
    background: var(--bg-slider) !important;
    border: 1px solid var(--border-slider) !important;
    border-radius: 12px !important;
    padding: 1.1rem 1.2rem 0.9rem 1.2rem !important;
    margin-bottom: 1.2rem !important;
    transition: border-color 0.22s, box-shadow 0.22s !important;
}}
[data-testid="stSlider"]:hover, .stSlider:hover {{
    border-color: rgba(124, 111, 255, 0.3) !important;
    box-shadow: 0 4px 18px rgba(124, 111, 255, 0.06) !important;
}}
[data-testid="stSlider"] label, .stSlider label {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    color: var(--text-btn-sec) !important;
    letter-spacing: 0.06em !important;
    margin-bottom: 0.75rem !important;
    text-transform: uppercase !important;
}}
/* Base track styling */
[data-testid="stSlider"] [data-baseweb="slider"] > div, .stSlider [data-baseweb="slider"] > div {{
    background-color: var(--slider-track) !important;
    height: 6px !important;
    border-radius: 4px !important;
}}
/* Selected range track (glowing gradient) */
[data-testid="stSlider"] [data-baseweb="slider"] > div > div, .stSlider [data-baseweb="slider"] > div > div {{
    background: linear-gradient(90deg, #7C6FFF, var(--brand-cyan)) !important;
    height: 6px !important;
    border-radius: 4px !important;
}}
/* Thumb knob */
[data-testid="stSlider"] [role="slider"], .stSlider [role="slider"] {{
    background-color: var(--slider-thumb-bg) !important;
    border: 2px solid var(--brand-cyan) !important;
    box-shadow: 0 0 12px var(--slider-glow) !important;
    width: 18px !important;
    height: 18px !important;
    transition: box-shadow 0.15s ease !important;
}}
[data-testid="stSlider"] [role="slider"]:hover, .stSlider [role="slider"]:hover {{
    box-shadow: 0 0 20px var(--slider-glow-hover) !important;
    border-color: var(--brand-cyan) !important;
}}
/* Value and label nodes */
[data-testid="stSlider"] div[data-baseweb="slider"] ~ div, .stSlider div[data-baseweb="slider"] ~ div {{
    color: var(--text-main) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 700;
}}

/* ── Hide "Press Enter to apply" helpers globally ── */
[data-testid="InputInstructions"], .stTextInput small {{
    display: none !important;
    visibility: hidden !important;
    height: 0px !important;
    margin: 0px !important;
    padding: 0px !important;
}}

/* ── Sidebar History Items ── */
.history-item {{
    border-radius: 8px;
    padding: 0.4rem 0.5rem;
    margin-bottom: 2px;
    cursor: pointer;
    transition: background 0.2s, border-color 0.2s;
    border: 1px solid transparent;
    background: transparent;
}}
.history-item.active-history {{
    background: rgba(124, 111, 255, 0.12) !important;
    border-color: rgba(124, 111, 255, 0.25) !important;
}}
.history-item:hover {{
    background: var(--bg-btn-sec) !important;
}}
.history-item .hist-title {{
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.78rem;
    font-weight: 600;
    line-height: 1.3;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}
.history-item .hist-date {{
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.65rem;
    color: var(--text-muted);
    margin-top: 1px;
}}

@media (max-width: 768px) {{
    .main .block-container {{
        padding-left: 0.85rem !important;
        padding-right: 0.85rem !important;
    }}
    .hero-title {{ font-size: 2.2rem !important; }}
    .hero-meta  {{ font-size: 0.62rem !important; line-height: 2.2 !important; }}
    .tc-val     {{ font-size: 1.4rem !important; }}
    .card       {{ padding: 0.9rem 1rem !important; }}
    .card-body  {{ font-size: 0.88rem !important; }}
    .msg-bubble {{ max-width: 95% !important; font-size: 0.88rem !important; }}
    .wordmark   {{ font-size: 2rem !important; }}
    .chat-section-title {{ font-size: 1.4rem !important; }}
    .empty-glyph  {{ font-size: 3.5rem !important; }}
    .empty-title  {{ font-size: 1.5rem !important; }}
    .await-card   {{ padding: 1.5rem 1rem !important; }}
}}
</style>
"""

def inject_styles(theme: str = "dark") -> None:
    """Inject Google Fonts link and all custom CSS into the Streamlit page, parameterized by theme."""
    theme_variables = LIGHT_THEME if theme == "light" else DARK_THEME
    st.markdown(_FONT_LINK, unsafe_allow_html=True)
    st.markdown(f"<style>{theme_variables}</style>", unsafe_allow_html=True)
    st.markdown(_CSS_TEMPLATE.format(), unsafe_allow_html=True)
