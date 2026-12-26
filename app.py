import os
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image, ImageDraw, ImageFont, ImageOps
import io
import base64
from html import escape
try:
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

st.set_page_config(page_title="Group 1 Linear Algebra", page_icon="📐", layout="wide", initial_sidebar_state="collapsed")

LATTE, SANGRIA, CORN = "#F3EFE5", "#075B45", "#C6A04A"  
INK, BLUE, GREEN, GOLD = "#252C29", "#8B1E2D", "#C6A04A", "#252C29"

plt.rcParams.update({
    "figure.facecolor": LATTE, "axes.facecolor": "#FAF8F1", "axes.edgecolor": INK,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "grid.color": "#D9D3C0", "grid.alpha": .7})

# STYLE
SITE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Inter:wght@400;500;600&display=swap');

:root {
  --emerald:#075B45; --emerald-deep:#04412F; --emerald-light:#0A6A50;
  --gold:#C6A04A; --gold-light:#F3DE9A; --gold-dark:#8E6B1E;
  --ivory:#F3EFE5; --ink:#252C29; --burgundy:#8B1E2D;
  --gold-grad:linear-gradient(135deg,#F3DE9A 0%,#C6A04A 40%,#8E6B1E 70%,#E8CB7C 100%);
  --gold-line:linear-gradient(90deg,rgba(198,160,74,0),#E8CB7C 20%,#C6A04A 50%,#E8CB7C 80%,rgba(198,160,74,0));
}

/* typography */
html, body, .stApp, .stApp p, .stApp li, .stApp label, .stApp td, .stApp th, .stApp input, .stApp textarea,
[data-testid="stCaptionContainer"] {font-family:'Inter',sans-serif; font-weight:400;}
h1, h2, h3, h4 {font-family:'Cormorant Garamond',Georgia,serif !important; color:#075B45 !important; letter-spacing:.005em;}
h1 {font-weight:600 !important; font-size:2.8rem !important; padding-bottom:.3em !important;
  background:var(--gold-grad) left bottom / 100% 1px no-repeat;}
h2 {font-weight:600 !important; font-size:2.1rem !important;}
h3 {font-weight:600 !important; font-size:1.6rem !important;}
h4 {font-weight:600 !important; font-size:1.3rem !important;}
.stApp button, .stApp button p {font-family:'Inter',sans-serif !important; font-weight:600 !important;}
html, body, .stApp, [data-testid="stMain"], [data-testid="stAppViewContainer"], section.main {scroll-behavior:smooth;}
[data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] {display:none;}
[data-testid="stMain"] {overflow-x:hidden;}
.block-container {max-width:1200px; padding:0 1.5rem 4rem !important;}
.anchor {display:block; height:0; margin-top:3.5rem; scroll-margin-top:84px;}

/* section eyebrow */
.eyebrow {font-family:'Inter',sans-serif; font-weight:600; font-size:.75rem; letter-spacing:.24em;
  text-transform:uppercase; color:#075B45;}
.eyebrow::before {content:""; display:inline-block; width:36px; height:1px; background:var(--gold-grad);
  vertical-align:middle; margin-right:12px;}
.eyebrow.plain::before {display:none;}

/* glossy glass cards */
.st-key-modbox, [class*="st-key-member"] {
  position:relative; border:1px solid transparent !important; border-radius:10px;
  background:linear-gradient(180deg,#FCFAF3 0%,#EFE8D4 100%) padding-box, var(--gold-grad) border-box;
  box-shadow:0 14px 32px rgba(4,65,47,.14), 0 2px 6px rgba(37,44,41,.08), inset 0 1px 0 rgba(255,255,255,.9);}
.st-key-modbox {padding:1.5rem;}
.st-key-modbox::before, [class*="st-key-member"]::before {
  content:""; position:absolute; left:0; right:0; top:0; height:72px; border-radius:10px 10px 0 0;
  background:linear-gradient(180deg,rgba(255,255,255,.35),rgba(255,255,255,0)); pointer-events:none;}
[class*="st-key-member"] {transition:transform .2s, box-shadow .2s;}
[class*="st-key-member"]:hover {transform:translateY(-3px);
  box-shadow:0 18px 38px rgba(4,65,47,.2), 0 0 14px rgba(198,160,74,.45), inset 0 1px 0 rgba(255,255,255,.9);}

/* image / plot frames */
[data-testid="stImage"] img {border:1px solid transparent; padding:6px; box-sizing:border-box; border-radius:6px;
  background:linear-gradient(#FAF8F1,#FAF8F1) padding-box, var(--gold-grad) border-box;
  box-shadow:0 8px 20px rgba(37,44,41,.14);}
[data-testid="stPlotlyChart"] {border:1px solid transparent; padding:8px; border-radius:6px;
  background:linear-gradient(#FAF8F1,#FAF8F1) padding-box, var(--gold-grad) border-box;
  box-shadow:0 8px 20px rgba(37,44,41,.14);}

/* Streamlit widgets */
button[data-baseweb="tab"] p {font-family:'Cormorant Garamond',Georgia,serif !important; font-size:1.25rem !important;
  font-weight:600 !important; letter-spacing:.02em;}
button[data-baseweb="tab"][aria-selected="true"] p {color:#075B45 !important;}
[data-baseweb="tab-list"] {border-bottom:1px solid rgba(198,160,74,.5);}
[data-baseweb="tab-highlight"] {background:var(--gold-grad) !important; height:2px !important;}
[data-baseweb="tab-border"] {background:transparent !important;}

.stButton > button, [data-testid="stDownloadButton"] > button {
  background:linear-gradient(180deg,#F3DE9A 0%,#D5B25C 45%,#B08A30 100%); color:#252C29 !important;
  border:1px solid #8E6B1E; border-radius:6px; letter-spacing:.04em;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.65), 0 4px 12px rgba(142,107,30,.35);
  transition:transform .15s, box-shadow .15s, filter .2s;}
.stButton > button p, [data-testid="stDownloadButton"] > button p {color:#252C29 !important;}
.stButton > button:hover, [data-testid="stDownloadButton"] > button:hover {
  transform:translateY(-2px); filter:brightness(1.06); border-color:#8E6B1E;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.65), 0 8px 18px rgba(142,107,30,.45), 0 0 12px rgba(243,222,154,.6);}

[data-testid="stExpander"] {border:1px solid rgba(198,160,74,.6) !important; border-radius:8px;
  background:rgba(255,255,255,.55);}
[data-baseweb="select"] > div, [data-baseweb="input"] {border-color:rgba(198,160,74,.75) !important;}
[data-baseweb="slider"] [role="slider"] {background:linear-gradient(180deg,#F3DE9A,#C6A04A) !important;
  box-shadow:0 0 0 3px rgba(7,91,69,.25), 0 2px 6px rgba(0,0,0,.3) !important;}
[data-testid="stAlert"] {border-radius:8px; border:1px solid rgba(198,160,74,.5);}
table {border-collapse:collapse;}
[data-testid="stTable"] th {color:#075B45; font-family:'Cormorant Garamond',Georgia,serif; font-size:1.15rem;}
[data-testid="stTable"] td, [data-testid="stTable"] th {border-bottom:1px solid rgba(198,160,74,.4) !important;}

/* navigation */
.topnav {position:fixed; top:0; left:0; right:0; height:64px; z-index:999; display:flex; align-items:center;
  justify-content:space-between; padding:0 32px; font-family:'Inter',sans-serif;
  background:linear-gradient(180deg,rgba(10,106,80,.94),rgba(5,74,56,.92));
  -webkit-backdrop-filter:blur(10px); backdrop-filter:blur(10px);
  box-shadow:0 1px 0 rgba(198,160,74,.65), 0 6px 20px rgba(0,0,0,.18), inset 0 1px 0 rgba(255,255,255,.14);}
.topnav .brand {font-family:'Cormorant Garamond',Georgia,serif; font-weight:700; font-size:1.35rem;
  letter-spacing:.03em; color:#F3EFE5 !important; text-decoration:none !important;}
.topnav .brand span {font-weight:500; font-style:italic; color:#E8CB7C; }
.topnav .links {display:flex; gap:30px;}
.topnav .links a {color:#F3EFE5 !important; text-decoration:none !important; font-weight:500; font-size:.78rem;
  letter-spacing:.16em; text-transform:uppercase; padding:6px 0; border-bottom:1px solid transparent;
  transition:color .2s, border-color .2s;}
.topnav .links a:hover, .topnav .links a:focus-visible, .topnav .links a.active {
  border-bottom-color:#E8CB7C; color:#F3DE9A !important; outline:none;}

/* hero */
.hero {position:relative; overflow:hidden; width:100vw; margin:-1rem 0 0 calc(50% - 50vw); scroll-margin-top:0;
  padding:136px 0 104px; border-bottom:2px solid; border-image:var(--gold-line) 1;
  background:
    radial-gradient(55% 70% at 78% 46%, rgba(70,160,130,.34), rgba(7,91,69,0) 70%),
    linear-gradient(180deg,#0A6A50 0%,#075B45 45%,#04412F 100%);}
/* one soft light-sweep across the hero */
.hero::after {content:""; position:absolute; inset:0; pointer-events:none;
  background:linear-gradient(105deg,transparent 42%,rgba(255,236,170,.09) 50%,transparent 58%);
  transform:translateX(-100%); animation:sheen 8s ease-in-out infinite;}
@keyframes sheen {0%,55% {transform:translateX(-100%);} 100% {transform:translateX(100%);}}
.hero-in {position:relative; z-index:1; max-width:1200px; margin:0 auto; padding:0 32px; display:grid;
  grid-template-columns:1.1fr .9fr; gap:56px; align-items:center;}
.hero .copy {position:relative; padding:34px 0 0 34px;}
.hero .copy::before {content:""; position:absolute; top:0; left:0; width:96px; height:96px;
  border-top:1px solid #C6A04A; border-left:1px solid #C6A04A;}
.hero .label {display:flex; align-items:center; gap:14px; font-family:'Inter',sans-serif; font-weight:600;
  font-size:.75rem; letter-spacing:.26em; color:#E8CB7C; margin-bottom:22px;}
.hero .label::before {content:""; width:40px; height:1px; background:var(--gold-grad);}
.hero h1.title {font-family:'Cormorant Garamond',Georgia,serif !important; font-weight:500 !important;
  font-size:clamp(2.6rem,5.6vw,4.4rem) !important; line-height:1.02; text-transform:uppercase; letter-spacing:.01em;
  margin:0 0 22px; padding:0 !important; border:none;
  background:linear-gradient(180deg,#FBEFC4 0%,#E5C671 45%,#B88F36 100%);
  -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; color:transparent !important;
  filter:drop-shadow(0 2px 8px rgba(0,0,0,.35));}
.hero h1.title em {font-style:italic; text-transform:none; font-weight:400; font-size:.9em;}
.hero h2.sub {font-family:'Cormorant Garamond',Georgia,serif !important; font-style:italic; font-weight:500 !important;
  font-size:clamp(1.5rem,2.8vw,2rem) !important; line-height:1.25; color:#EADFC0 !important; margin:0 0 20px; padding:0;}
.hero p.desc {font-family:'Inter',sans-serif; font-size:1.05rem; line-height:1.7; color:#E8E1CF;
  max-width:34rem; margin:0 0 36px;}
.hero .ctas {display:flex; gap:16px; flex-wrap:wrap;}
.hero svg {width:100%; height:auto; max-width:520px; justify-self:end;
  filter:drop-shadow(0 12px 24px rgba(0,0,0,.28));}

/* buttons */
.btn {position:relative; overflow:hidden; display:inline-block; font-family:'Inter',sans-serif; font-weight:600;
  font-size:.8rem; letter-spacing:.14em; text-transform:uppercase; padding:15px 30px; border-radius:3px;
  text-decoration:none !important; transition:filter .2s, background .2s, transform .15s, box-shadow .2s;}
.btn.primary {color:#252C29 !important; border:1px solid #8E6B1E;
  background:linear-gradient(180deg,#F3DE9A 0%,#D5B25C 45%,#B08A30 100%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.6), 0 6px 16px rgba(0,0,0,.28);}
.btn.primary::before {content:""; position:absolute; left:0; right:0; top:0; height:50%;
  background:linear-gradient(180deg,rgba(255,255,255,.35),rgba(255,255,255,0)); pointer-events:none;}
.btn.primary:hover {filter:brightness(1.07); transform:translateY(-2px);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.6), 0 10px 22px rgba(0,0,0,.32), 0 0 14px rgba(243,222,154,.55);}
.btn.ghost {background:transparent; color:#F3DE9A !important; border:1px solid rgba(198,160,74,.85);}
.btn.ghost:hover {background:rgba(198,160,74,.14); transform:translateY(-2px);}
.btn:focus-visible {outline:3px solid #F3EFE5; outline-offset:3px;}

@media (max-width:900px) {
  .hero {padding:112px 0 72px;}
  .hero-in {grid-template-columns:1fr; gap:40px;}
  .hero svg {justify-self:center; max-width:420px;}
}
@media (max-width:560px) {
  .topnav {padding:0 16px;} .topnav .brand span {display:none;}
  .topnav .links {gap:14px;} .topnav .links a {font-size:.68rem; letter-spacing:.1em;}
  .hero-in {padding:0 20px;} .hero .copy {padding:28px 0 0 22px;}
  .btn {width:100%; text-align:center; box-sizing:border-box;}
  .block-container {padding:0 1rem 3rem !important;}
  h1 {font-size:2.2rem !important;}
}

.st-key-teamtitle h1 {background:none !important; padding-bottom:0 !important;}

/* team cards */
[class*="st-key-member"] {padding:0 !important; overflow:hidden;}
[class*="st-key-member"]::before {display:none;}
.flip {display:block; width:100%; position:relative; cursor:pointer; perspective:1100px;}
.flip input {position:absolute; opacity:0; width:1px; height:1px; pointer-events:none;}
.flip .inner {position:relative; width:100%; aspect-ratio:3 / 4; transform-style:preserve-3d;
  transition:transform .7s cubic-bezier(.4,.2,.2,1);}
.flip input:checked + .inner {transform:rotateY(180deg);}
.flip input:focus-visible + .inner {outline:3px solid #C6A04A; outline-offset:-6px;}
.flip .face {position:absolute; inset:0; box-sizing:border-box;
  backface-visibility:hidden; -webkit-backface-visibility:hidden;}
.flip .front img {display:block; width:100%; height:100%; object-fit:cover;}
.flip .back {transform:rotateY(180deg); display:flex; flex-direction:column; justify-content:center; align-items:center;
  gap:10px; padding:20px; text-align:center;
  background:radial-gradient(80% 60% at 50% 0%, rgba(70,160,130,.3), rgba(7,91,69,0) 70%),
             linear-gradient(180deg,#0A6A50 0%,#04412F 100%);}
.flip .back, .flip .back * {color:#F3EFE5;}
.flip .back .name {font-family:'Cormorant Garamond',Georgia,serif; font-weight:600; font-size:1.7rem; line-height:1.1;}
.flip .back .rule {width:44px; height:1px; background:var(--gold-grad);}
.flip .back .lbl {display:block; font-size:.68rem; font-weight:600; letter-spacing:.2em; text-transform:uppercase;
  color:#E8E1CF; margin-bottom:2px;}
.flip .back .val {display:block; font-size:1.05rem; font-weight:500;}


[class*="st-key-member"], [class*="st-key-member"]:hover {
  border:none !important; background:none !important; box-shadow:none !important;
  overflow:visible !important; transform:none;}

.flip .face {
  overflow:hidden; border-radius:12px; border:2px solid transparent;
  box-shadow:0 10px 24px rgba(4,65,47,.18);}
.flip .front {
  background:linear-gradient(#FAF8F1,#FAF8F1) padding-box, var(--gold-grad) border-box;}
.flip .back {
  background:linear-gradient(180deg,#0A6A50 0%,#04412F 100%) padding-box, var(--gold-grad) border-box;}

/* gentle lift on hover */
.flip {transition:transform .2s;}
.flip:hover {transform:translateY(-4px);}

/* keyboard focus ring follows the card */
.flip input:focus-visible + .inner {outline:none;}
.flip input:focus-visible + .inner .face {box-shadow:0 0 0 3px rgba(198,160,74,.6);}

/* footer */
.site-footer {position:relative; width:100vw; margin:5rem 0 -4rem calc(50% - 50vw); color:#E8E1CF;
  font-family:'Inter',sans-serif; border-top:2px solid; border-image:var(--gold-line) 1;
  background:radial-gradient(50% 120% at 85% 0%, rgba(70,160,130,.22), rgba(7,91,69,0) 70%),
             linear-gradient(180deg,#075B45 0%,#04412F 100%);}
.footer-in {max-width:1200px; margin:0 auto; padding:56px 32px 36px; display:grid;
  grid-template-columns:1.4fr 1fr 1fr; gap:48px;}
.footer-brand {font-family:'Cormorant Garamond',Georgia,serif; font-weight:700; font-size:1.9rem;
  letter-spacing:.02em; color:#F3EFE5; line-height:1.1; margin-bottom:12px;}
.footer-brand span {font-style:italic; font-weight:500; color:#E8CB7C;}
.footer-tag {font-size:.95rem; line-height:1.7; color:#D8D0BA; max-width:24rem; margin:0;}
.f-title {display:flex; align-items:center; gap:12px; font-weight:600; font-size:.72rem; letter-spacing:.24em;
  text-transform:uppercase; color:#E8CB7C; margin-bottom:16px;}
.f-title::before {content:""; width:28px; height:1px; background:var(--gold-grad);}
.site-footer .f-links a {display:block; width:fit-content; color:#E8E1CF !important; text-decoration:none !important;
  font-size:.92rem; padding:4px 0; border-bottom:1px solid transparent; transition:color .2s, border-color .2s;}
.site-footer .f-links a:hover, .site-footer .f-links a:focus-visible {color:#F3DE9A !important;
  border-bottom-color:rgba(232,203,124,.7); outline:none;}
.site-footer .f-info {font-size:.92rem; line-height:1.9; color:#D8D0BA; margin:0;}
.site-footer .f-info b {color:#F3EFE5; font-weight:600;}
.footer-bottom {border-top:1px solid rgba(198,160,74,.35);}
.footer-bottom-in {max-width:1200px; margin:0 auto; padding:18px 32px; display:flex; align-items:center;
  justify-content:space-between; gap:16px; flex-wrap:wrap; font-size:.8rem; letter-spacing:.04em; color:#BFB79F;}
.site-footer a.totop {color:#F3DE9A !important; text-decoration:none !important; font-weight:600;
  font-size:.72rem; letter-spacing:.18em; text-transform:uppercase; padding:8px 16px; border-radius:3px;
  border:1px solid rgba(198,160,74,.8); transition:background .2s, transform .15s;}
.site-footer a.totop:hover {background:rgba(198,160,74,.16); transform:translateY(-2px);}
@media (max-width:900px) {.footer-in {grid-template-columns:1fr; gap:32px; padding:44px 24px 28px;}
  .footer-bottom-in {padding:16px 24px;}}

/* scroll-in animation for cards */
@supports (animation-timeline: view()) {
  @keyframes rise {from {opacity:0; transform:translateY(16px);} to {opacity:1; transform:none;}}
  .st-key-modbox, [class*="st-key-member"], .eyebrow {animation:rise linear both; animation-timeline:view();
    animation-range:entry 0% entry 35%;}
}
@media (prefers-reduced-motion: reduce) {
  * {animation:none !important; transition:none !important; scroll-behavior:auto !important;}
}
</style>
"""

NAV_HTML = (
    '<nav class="topnav" aria-label="Main navigation">'
    '<a class="brand" href="#home">Group 1<span> · Linear Algebra</span></a>'
    '<div class="links"><a href="#home">Home</a><a href="#about">About</a>'
    '<a href="#modules">Modules</a><a href="#team">Our Team</a></div></nav>')


NAV_JS = """
<script>
const w = window.parent, d = w.document;
const ids = ["home", "about", "modules", "team"];
const main = d.querySelector('[data-testid="stMain"]') || d.querySelector("section.main");
function update() {
  let cur = "home";
  ids.forEach(id => { const el = d.getElementById(id); if (el && el.getBoundingClientRect().top <= 140) cur = id; });
  d.querySelectorAll(".topnav .links a").forEach(a => a.classList.toggle("active", a.getAttribute("href") === "#" + cur));
}
if (w.__navSpy) { w.removeEventListener("scroll", w.__navSpy, true); }
w.__navSpy = update;
w.addEventListener("scroll", update, {passive: true, capture: true});
update();
</script>
"""


def hero_svg():
    grid = "".join(f"M{x} 20V420" for x in range(40, 481, 40)) + "".join(f"M20 {y}H500" for y in range(20, 421, 40))
    mk = lambda i, c: (f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                       f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
    ser = 'font-family="Cormorant Garamond,Georgia,serif" font-style="italic" fill="#F3EFE5"'
    num = 'font-family="Cormorant Garamond,Georgia,serif" fill="#F3EFE5"'
    gold_grad = ('<linearGradient id="goldg" x1="0" y1="0" x2="1" y2="1">'
                 '<stop offset="0" stop-color="#F3DE9A"/><stop offset=".5" stop-color="#C6A04A"/>'
                 '<stop offset="1" stop-color="#8E6B1E"/></linearGradient>')
    return (
        '<svg viewBox="0 0 520 440" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        f'<defs>{mk("ahg", "#E5C671")}{mk("ahi", "#F3EFE5")}{gold_grad}</defs>'
        f'<path d="{grid}" stroke="#C6A04A" stroke-opacity=".16" stroke-width=".75" fill="none"/>'
        '<path d="M20 260H505M200 425V15" stroke="#F3EFE5" stroke-opacity=".7" stroke-width="1" fill="none" '
        'marker-end="url(#ahi)"/>'
        f'<text x="500" y="284" font-size="18" {ser}>x</text><text x="212" y="28" font-size="18" {ser}>y</text>'
        '<path d="M200 260H280V180H200Z" stroke="#F3EFE5" stroke-opacity=".55" stroke-dasharray="4 5" '
        'stroke-width=".9" fill="none"/>'
        '<path d="M200 260H280L328 180H248Z" fill="#C6A04A" fill-opacity=".14" stroke="url(#goldg)" stroke-width="1.5"/>'
        '<path d="M200 260L352 126" stroke="url(#goldg)" stroke-width="2.5" fill="none" marker-end="url(#ahg)"/>'
        '<path d="M200 260L118 176" stroke="#F3EFE5" stroke-width="2" fill="none" marker-end="url(#ahi)"/>'
        '<path d="M250 260A50 50 0 0 0 237.6 227.1" stroke="#E5C671" stroke-width="1.2" fill="none"/>'
        f'<text x="256" y="245" font-size="21" {ser}>θ</text>'
        f'<text x="364" y="122" font-size="26" {ser}>v</text>'
        f'<text x="92" y="170" font-size="26" {ser}>u</text>'
        '<circle cx="200" cy="260" r="4" fill="#E5C671"/>'
        '<rect x="330" y="308" width="170" height="104" fill="#042F24" fill-opacity=".6" stroke="url(#goldg)" '
        'stroke-width="1.2"/>'
        f'<text x="344" y="368" font-size="28" font-style="italic" {num}>A =</text>'
        '<path d="M404 326H396V394H404M486 326H494V394H486" stroke="#E5C671" stroke-width="1.5" fill="none"/>'
        f'<g font-size="26" font-weight="600" text-anchor="middle" {num}>'
        '<text x="424" y="354">1</text><text x="462" y="354">0.6</text>'
        '<text x="424" y="386">0</text><text x="462" y="386">1</text></g></svg>')


def hero():
    st.markdown(
        '<section class="hero" id="home"><div class="hero-in"><div class="copy">'
        '<div class="label">INDUSTRIAL ENGINEERING</div>'
        '<h1 class="title">Linear Algebra <em>in</em> Action.</h1>'
        '<p class="desc">Discover mathematical concepts through interactive visualizations and practical applications.</p>'
        '<div class="ctas"><a class="btn primary" href="#modules">Explore Modules →</a>'
        '<a class="btn ghost" href="#about">About the Project</a></div></div>'
        + hero_svg() + '</div></section>', unsafe_allow_html=True)


def anchor(name):
    st.markdown(f'<div id="{name}" class="anchor"></div>', unsafe_allow_html=True)


def eyebrow(text, plain=False):          # plain=True: no gold dash in front of the label
    st.markdown(f'<div class="eyebrow{" plain" if plain else ""}">{text}</div>', unsafe_allow_html=True)

st.markdown(SITE_CSS, unsafe_allow_html=True)

# DATA 
MEMBERS = [
    {"name": "Abram Martio Bresta Situmeang", "student_id": "004202500001", "position": "Project Leader", "photo": "abram.jpg"},
    {"name": "Dinnah Mariah", "student_id": "004202500014", "position": "Designer / Documenter", "photo": "dinnah.jpeg"},
    {"name": "Muhammad Bagus Satrio", "student_id": "004202500098", "position": "Researcher", "photo": "bagus.jpeg"},
    {"name": "Syarla Dzakiyah", "student_id": "004202500134", "position": "Designer", "photo": "syarla.jpeg"},
]

def overview():
    st.title("About the Project")
    st.write("**Linear Algebra in Action** is the Linear Algebra final project of Group 1. "
             "Instead of only reading formulas, you can type your own vectors, upload your own image and watch "
             "linear algebra happen: every result is calculated live, shown with its formula and drawn on screen.")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Vector Operations")
        st.markdown("Eight operations in 2D and 3D: addition, subtraction, scalar multiplication, dot product, "
                    "cross product, magnitude, angle between vectors and projection. The plots are interactive, "
                    "and the cross product can be rotated in 3D.")
    with c2:
        st.subheader("Geometric Transformations")
        st.markdown("Upload an image and apply rotation, scaling, reflection, shearing and translation. "
                    "Combine them in any order, see the matrix behind every step, and download the result.")
    st.subheader("Objectives")
    st.markdown("""
- Understand vectors and matrices as geometric objects, not only as lists of numbers.
- Connect each formula with its graphic: every operation shows the formula, the result and a plot.
- Show how one 3×3 matrix, or a product of matrices, transforms an image.
- Build, test and deploy a complete web application as a team with Python, GitHub and Streamlit Community Cloud.
""")
    st.subheader("Technologies Used")
    st.table({"Tool": ["Python", "Visual Studio Code", "Streamlit", "NumPy", "Plotly", "Matplotlib", "Pillow",
                       "GitHub", "Streamlit Community Cloud"],
              "Purpose": ["Mathematical operations and logic", "Write, run and debug code",
                          "Interactive web interface", "Vector and matrix computation",
                          "Interactive 2D / 3D vector plots", "Backup static plots",
                          "Image loading and transformation", "Store and manage source code",
                          "Deploy the app online"]})


PHOTO_W, PHOTO_H = 720, 960      


@st.cache_data(show_spinner=False)
def photo_uri(fname, mtime):
    """Load photos/<fname>, fix phone rotation, crop to 3:4 keeping the top (heads), return a data-URI."""
    path = os.path.join("photos", fname)
    if os.path.exists(path):
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        im = ImageOps.fit(im, (PHOTO_W, PHOTO_H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.2))
    else:                                                      # placeholder silhouette
        im = Image.new("RGB", (PHOTO_W, PHOTO_H), CORN)
        d = ImageDraw.Draw(im)
        d.ellipse([240, 190, 480, 430], fill=SANGRIA)
        d.ellipse([110, 480, 610, 1100], fill=SANGRIA)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=90, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def members():
    with st.container(key="teamtitle"):
        st.title("Our Team")
    for i, (col, m) in enumerate(zip(st.columns(4), MEMBERS)):
        with col, st.container(key=f"member{i}"):
            name = escape(str(m.get("name", "Name")))                 # .get: a missing key shows "-" instead of crashing
            sid = escape(str(m.get("student_id", "-")))
            pos = escape(str(m.get("position", "-")))
            fname = m.get("photo", "")
            p = os.path.join("photos", fname)
            mtime = os.path.getmtime(p) if fname and os.path.exists(p) else 0
            st.markdown(      # one line of HTML, no blank lines: checkbox + label = click to flip
                '<div class="member"><label class="flip" title="Click to flip">'
                f'<input type="checkbox" aria-label="Show details for {name}">'
                '<div class="inner"><div class="face front">'
                f'<img src="{photo_uri(fname, mtime)}" alt="{name}"></div>'
                f'<div class="face back"><div class="name">{name}</div><div class="rule"></div>'
                f'<div><span class="lbl">Student ID</span><span class="val">{sid}</span></div>'
                f'<div><span class="lbl">Position</span><span class="val">{pos}</span></div>'
                '</div></div></label></div>',
                unsafe_allow_html=True)


# VECTORS
def arc(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if min(na, nb) < 1e-9:
        return None
    ua, ub = a / na, b / nb
    th = np.arccos(np.clip(ua @ ub, -1, 1))
    if th < 1e-6 or abs(th - np.pi) < 1e-6:
        return None
    t = np.linspace(0, 1, 30)[:, None]
    return .3 * min(na, nb) * (np.sin((1 - t) * th) * ua + np.sin(t * th) * ub) / np.sin(th)


def draw(items, dim, title):
    fig = plt.figure(figsize=(6.5, 6))
    ax = fig.add_subplot(111, projection="3d" if dim == 3 else None)
    pts, handles = [np.zeros(3)], []
    for it in items:
        c = it["c"]
        if it["k"] == "arrow":
            o, v = it["o"], it["v"]
            pts += [o, o + v]
            if dim == 2:
                ax.annotate("", xy=(o + v)[:2], xytext=o[:2],
                            arrowprops=dict(arrowstyle="-|>", color=c, lw=2.5, mutation_scale=18))
            else:
                ax.quiver(*o, *v, color=c, linewidth=2.5, arrow_length_ratio=.12)
            handles.append(Line2D([0], [0], color=c, lw=3, label=it["l"]))
        elif it["k"] == "line":
            q = np.array(it["p"], float)
            pts += list(q)
            ax.plot(*q[:, :dim].T, color=c, ls=it.get("ls", "--"), lw=2)
        else:
            q = np.array(it["p"], float)
            pts += list(q)
            if dim == 2:
                ax.fill(q[:, 0], q[:, 1], color=c, alpha=.2)
            else:
                ax.add_collection3d(Poly3DCollection([q], facecolor=c, alpha=.25))
    pts = np.array(pts)[:, :dim]
    lo, hi = pts.min(0), pts.max(0)
    mid, r = (lo + hi) / 2, max((hi - lo).max() / 2 * 1.2, 1)
    ax.set_xlim(mid[0] - r, mid[0] + r)
    ax.set_ylim(mid[1] - r, mid[1] + r)
    if dim == 3:
        ax.set_zlim(mid[2] - r, mid[2] + r)
        ax.set_zlabel("z")
        ax.set_box_aspect((1, 1, 1))
    else:
        ax.set_aspect("equal")
        ax.axhline(0, color=INK, lw=.8)
        ax.axvline(0, color=INK, lw=.8)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True)
    ax.legend(handles=handles, loc="upper left")
    ax.set_title(title, color=SANGRIA)
    return fig


def draw_plotly(items, dim, title, extra=None):
    rgba = lambda h, a: f"rgba({int(h[1:3], 16)},{int(h[3:5], 16)},{int(h[5:7], 16)},{a})"
    pts = [np.zeros(3)]
    for it in items:
        pts += [it["o"], it["o"] + it["v"]] if it["k"] == "arrow" else list(np.array(it["p"], float))
    pts += [np.array(e, float) for e in (extra or [])]   # keeps the axes fixed while a slider moves
    P = np.array(pts)[:, :dim]
    lo, hi = P.min(0), P.max(0)
    mid, r = (lo + hi) / 2, max((hi - lo).max() / 2 * 1.2, 1)
    fig = go.Figure()
    for it in items:
        c = it["c"]
        if it["k"] == "arrow":
            o, v = it["o"], it["v"]
            t, ln_v = o + v, np.linalg.norm(it["v"])
            if dim == 2:
                fig.add_trace(go.Scatter(x=[o[0], t[0]], y=[o[1], t[1]], mode="lines+markers",
                                         line=dict(color=c, width=4), name=it["l"],
                                         marker=dict(symbol="arrow", size=[0, 16], angleref="previous", color=c)))
            else:
                fig.add_trace(go.Scatter3d(x=[o[0], t[0]], y=[o[1], t[1]], z=[o[2], t[2]], mode="lines",
                                           line=dict(color=c, width=7), name=it["l"]))
                d = v / ln_v if ln_v > 1e-9 else np.zeros(3)     # zero vector -> invisible cone
                fig.add_trace(go.Cone(x=[t[0]], y=[t[1]], z=[t[2]], u=[d[0]], v=[d[1]], w=[d[2]], anchor="tip",
                                      sizemode="absolute", sizeref=r * .18, showscale=False, cmin=0, cmax=1,
                                      colorscale=[[0, c], [1, c]], hoverinfo="skip", showlegend=False))
        elif it["k"] == "line":
            q = np.array(it["p"], float)
            kw = dict(mode="lines", line=dict(color=c, width=3, dash="dash" if it.get("ls", "--") == "--" else "solid"),
                      showlegend=False, hoverinfo="skip")
            fig.add_trace(go.Scatter(x=q[:, 0], y=q[:, 1], **kw) if dim == 2
                          else go.Scatter3d(x=q[:, 0], y=q[:, 1], z=q[:, 2], **kw))
        else:
            q = np.array(it["p"], float)
            if dim == 2:
                fig.add_trace(go.Scatter(x=list(q[:, 0]) + [q[0, 0]], y=list(q[:, 1]) + [q[0, 1]], fill="toself",
                                         mode="lines", line=dict(width=0), fillcolor=rgba(c, .15),
                                         showlegend=False, hoverinfo="skip"))
            else:
                fig.add_trace(go.Mesh3d(x=q[:, 0], y=q[:, 1], z=q[:, 2], i=[0, 0], j=[1, 2], k=[2, 3], color=c,
                                        opacity=.25, showlegend=False, hoverinfo="skip"))
    rng = lambda i: [mid[i] - r, mid[i] + r]
    grid = dict(gridcolor="#D9D3C0", zerolinecolor=INK, linecolor=INK)
    layout = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FAF8F1", height=520,
                  font=dict(family="Inter, sans-serif", color=INK), margin=dict(l=0, r=0, t=40, b=0),
                  legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0))
    if dim == 3:
        ax = lambda i, nm: dict(range=rng(i), title=nm, backgroundcolor="#FAF8F1", showbackground=True, **grid)
        fig.update_layout(scene=dict(xaxis=ax(0, "x"), yaxis=ax(1, "y"), zaxis=ax(2, "z"), aspectmode="cube"), **layout)
    else:
        fig.update_layout(dragmode="pan", xaxis=dict(range=rng(0), title="x", **grid),
                          yaxis=dict(range=rng(1), title="y", scaleanchor="x", **grid), **layout)
    return fig


HOW = {
    "Vector Addition": (r"\mathbf{a}+\mathbf{b}=(a_1+b_1,\ a_2+b_2,\ a_3+b_3)",
                        "Add matching components. Geometrically, place b at the tip of a: the sum is the diagonal of the parallelogram they form."),
    "Vector Subtraction": (r"\mathbf{a}-\mathbf{b}=(a_1-b_1,\ a_2-b_2,\ a_3-b_3)",
                           "Subtract matching components. The vector a − b points from the tip of b to the tip of a."),
    "Scalar Multiplication": (r"k\mathbf{a}=(ka_1,\ ka_2,\ ka_3)",
                              "Every component is multiplied by k. The size of k scales the length, and a negative k flips the direction."),
    "Dot Product": (r"\mathbf{a}\cdot\mathbf{b}=a_1b_1+a_2b_2+a_3b_3=\|\mathbf{a}\|\|\mathbf{b}\|\cos\theta",
                    "The result is a number, not a vector. It measures how much the vectors point the same way. The dashed line shows the projection of a onto b."),
    "Cross Product": (r"\mathbf{a}\times\mathbf{b}=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1)",
                      "Gives a vector perpendicular to both a and b (right-hand rule). Its length equals the area of the parallelogram spanned by a and b. Only defined in 3D. Drag the plot to rotate it."),
    "Vector Magnitude": (r"\|\mathbf{a}\|=\sqrt{a_1^2+a_2^2+a_3^2}",
                         "The length of the vector, from the Pythagorean theorem. Dividing a by its length gives the unit vector."),
    "Angle Between Two Vectors": (r"\theta=\arccos\dfrac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\|\mathbf{b}\|}",
                                  "Uses the dot product to recover the angle. Both vectors must be non-zero."),
    "Vector Projection": (r"\mathrm{proj}_{\mathbf{b}}\mathbf{a}=\dfrac{\mathbf{a}\cdot\mathbf{b}}{\mathbf{b}\cdot\mathbf{b}}\,\mathbf{b}",
                          "The shadow of a on the line through b. The dashed line is the part of a perpendicular to b."),
}


def vec_inputs(label, key, defaults, dim):
    st.markdown(f"**{label}**")
    cols = st.columns(dim)
    vals = [cols[i].number_input("xyz"[i], value=float(defaults[i]), step=1.0, key=f"{key}{i}")
            for i in range(dim)]
    return np.array(vals + [0.0] * (3 - dim))


@st.fragment
def vectors():
    st.header("Vector Operations and Visualization")
    ops = ["Vector Addition", "Vector Subtraction", "Scalar Multiplication", "Dot Product",
           "Cross Product", "Vector Magnitude", "Angle Between Two Vectors", "Vector Projection"]
    op = st.selectbox("Choose an operation", ops)
    if op == "Cross Product":
        dim = 3
        st.info("The cross product is defined for 3D vectors, so 3D is used here.")
    else:
        dim = 3 if st.radio("Dimension", ["2D", "3D"], horizontal=True) == "3D" else 2

    b, k = np.zeros(3), 1.0
    if op == "Scalar Multiplication":
        st.markdown("**Vector a and scalar k**")
        row, _ = st.columns([2, 1])
        cols = row.columns(dim + 1)          # x, y, (z) and k all in one row
        a = np.array([cols[i].number_input("xyz"[i], value=float((3, 2, 1)[i]), step=1.0, key=f"a{i}")
                      for i in range(dim)] + [0.0] * (3 - dim))
        k = cols[dim].number_input("k", -3.0, 3.0, 2.0, 0.1, key="k_scalar")
    else:
        c1, c2, _ = st.columns(3)
        with c1:
            a = vec_inputs("Vector a", "a", (3, 2, 1), dim)
        if op != "Vector Magnitude":
            with c2:
                b = vec_inputs("Vector b", "b", (1, 3, 2), dim)

    n = np.linalg.norm
    O = np.zeros(3)
    arr = lambda o, v, c, l: dict(k="arrow", o=np.array(o, float), v=np.array(v, float), c=c, l=l)
    ln = lambda p, c=GOLD, ls="--": dict(k="line", p=p, c=c, ls=ls)
    poly = lambda p: dict(k="poly", p=p, c=GOLD)
    f = lambda v: "(" + ", ".join(f"{x:.4g}" for x in v[:dim]) + ")"
    A, B = arr(O, a, SANGRIA, "a"), arr(O, b, BLUE, "b")
    if n(a) < 1e-9:
        st.info("Vector a is the zero vector, which has no length or direction.")
    if op not in ("Scalar Multiplication", "Vector Magnitude") and n(b) < 1e-9:
        st.info("Vector b is the zero vector, which has no length or direction.")

    if op in ("Angle Between Two Vectors", "Vector Projection") and (n(a) < 1e-9 or n(b) < 1e-9):
        st.warning("Both vectors must be non-zero for this operation.")
        return
    theta = np.degrees(np.arccos(np.clip(a @ b / (n(a) * n(b)), -1, 1))) if n(a) > 1e-9 and n(b) > 1e-9 else None
    A_arc = arc(a, b)

    bold = lambda x: rf"\mathbf{{{x}}}"
    ba, bb = bold("a"), bold("b")
    R = range(dim)
    q = lambda x: f"({x + 0.0:.4g})"                                  # bracketed number
    p = lambda x: f"({x + 0.0:.4g})" if x < 0 else f"{x + 0.0:.4g}"  # bracket negatives only
    pm = lambda items: r"\begin{pmatrix}" + r"\\".join(items) + r"\end{pmatrix}"
    col = lambda v: pm([f"{x + 0.0:.4g}" for x in v[:dim]])
    steps = []
    if op == "Vector Addition":
        r = a + b
        items = [poly([O, a, r, b]), A, B, arr(O, r, GREEN, "a + b")]
        text = [rf"${ba}+{bb}={f(a)}+{f(b)}={f(r)}$"]
        s2 = pm([f"{p(a[i])}+{p(b[i])}" for i in R])
        steps = [("Write the vectors in component form.", rf"{ba}={col(a)},\qquad {bb}={col(b)}"),
                 ("Add the matching components.", rf"{ba}+{bb}={s2}"),
                 ("Simplify.", rf"{ba}+{bb}={col(r)}")]
    elif op == "Vector Subtraction":
        r = a - b
        items = [A, B, arr(b, r, GREEN, "a − b")]
        text = [rf"${ba}-{bb}={f(a)}-{f(b)}={f(r)}$"]
        s2 = pm([f"{p(a[i])}-{p(b[i])}" for i in R])
        steps = [("Write the vectors in component form.", rf"{ba}={col(a)},\qquad {bb}={col(b)}"),
                 ("Subtract the matching components.", rf"{ba}-{bb}={s2}"),
                 ("Simplify.", rf"{ba}-{bb}={col(r)}")]
    elif op == "Scalar Multiplication":
        r = k * a
        items = [A, arr(O, r, GREEN, f"{k:g}·a")]
        text = [rf"$k{ba}={k:g}\times{f(a)}={f(r)}$",
                "If |k| > 1 the vector stretches, if |k| < 1 it shrinks, and if k < 0 it reverses direction."]
        if k == 0:
            text.append("k = 0 gives the zero vector.")
        s2 = pm([f"{p(k)}\\cdot{p(a[i])}" for i in R])
        steps = [("Write the scalar and the vector.", rf"k={k:g},\qquad {ba}={col(a)}"),
                 ("Multiply every component by k.", rf"k{ba}={s2}"),
                 ("Simplify.", rf"k{ba}={col(r)}")]
    elif op == "Dot Product":
        d = a @ b
        items = [A, B]
        if n(b) > 1e-9:
            pr = d / (b @ b) * b
            items += [arr(O, pr, GREEN, "proj of a on b"), ln([pr, a])]
        items += [ln(A_arc, GOLD, "-")] if A_arc is not None else []
        terms = "+".join(f"{q(a[i])}{q(b[i])}" for i in R)
        text = [rf"${ba}\cdot{bb}={terms}={d:.4g}$"]
        if theta is not None:
            text.append(rf"Angle between them: $\theta={theta:.2f}^\circ$")
        text.append("Positive: similar direction. Zero: perpendicular. Negative: opposite sides.")
        steps = [("Write the vectors in component form.", rf"{ba}={col(a)},\qquad {bb}={col(b)}"),
                 ("Multiply the matching components.", rf"{ba}\cdot{bb}={terms}"),
                 ("Calculate each product.", rf"{ba}\cdot{bb}=" + "+".join(p(a[i] * b[i]) for i in R)),
                 ("Add them up.", rf"{ba}\cdot{bb}={d:.4g}")]
    elif op == "Cross Product":
        r = np.cross(a, b)
        items = [poly([O, a, a + b, b]), A, B, arr(O, r, GREEN, "a × b")]
        axb = rf"({ba}\times{bb})"
        text = [rf"${ba}\times{bb}={f(r)}$",
                rf"$\|{ba}\times{bb}\|={n(r):.4g}$ is the area of the shaded parallelogram.",
                rf"Check: ${axb}\cdot{ba}={r @ a:.3g}$ and ${axb}\cdot{bb}={r @ b:.3g}$ (both 0, so a × b is perpendicular to a and b)."]
        if np.allclose(r, 0):
            text.append("a and b are parallel (or one is zero), so a × b = 0 and the parallelogram has no area.")
        pr_ = [(1, 2), (2, 0), (0, 1)]
        sym = pm([r"a_2b_3-a_3b_2", r"a_3b_1-a_1b_3", r"a_1b_2-a_2b_1"])
        sb = pm([f"{q(a[i])}{q(b[j])}-{q(a[j])}{q(b[i])}" for i, j in pr_])
        pd = pm([f"{a[i] * b[j] + 0.0:.4g}-{p(a[j] * b[i])}" for i, j in pr_])
        sq = "+".join(f"{r[i] ** 2 + 0.0:.4g}" for i in range(3))
        steps = [("Write the vectors in component form.", rf"{ba}={col(a)},\qquad {bb}={col(b)}"),
                 ("Use the cross product formula.", rf"{ba}\times{bb}={sym}"),
                 ("Substitute the numbers.", rf"{ba}\times{bb}={sb}"),
                 ("Calculate the products.", rf"{ba}\times{bb}={pd}"),
                 ("Simplify.", rf"{ba}\times{bb}={col(r)}"),
                 ("Length = area of the parallelogram.", rf"\|{ba}\times{bb}\|=\sqrt{{{sq}}}={n(r):.4g}")]
    elif op == "Vector Magnitude":
        path = [O, [a[0], 0, 0], [a[0], a[1], 0], a] if dim == 3 else [O, [a[0], 0, 0], a]
        items = [A, ln(path)]
        sq = "+".join(f"{q(a[i])}^2" for i in R)
        text = [rf"$\|{ba}\|=\sqrt{{{sq}}}={n(a):.4g}$"]
        if n(a) > 1e-9:
            text.append(rf"Unit vector: $\hat{{{ba}}}={f(a / n(a))}$")
        sq2 = "+".join(f"{a[i] ** 2 + 0.0:.4g}" for i in R)
        steps = [("Square each component and add.", rf"\|{ba}\|=\sqrt{{{sq}}}=\sqrt{{{sq2}}}"),
                 ("Take the square root.", rf"\|{ba}\|=\sqrt{{{n(a) ** 2:.4g}}}={n(a):.4g}")]
        if n(a) > 1e-9:
            steps.append(("Divide the vector by its length to get the unit vector.",
                          rf"\hat{{{ba}}}=\dfrac{{{ba}}}{{\|{ba}\|}}=\dfrac{{1}}{{{n(a):.4g}}}{col(a)}={col(a / n(a))}"))
    elif op == "Angle Between Two Vectors":
        items = [A, B] + ([ln(A_arc, GOLD, "-")] if A_arc is not None else [])
        text = [rf"$\cos\theta=\dfrac{{{ba}\cdot{bb}}}{{\|{ba}\|\,\|{bb}\|}}=\dfrac{{{a @ b:.4g}}}{{{n(a):.4g}\times{n(b):.4g}}}$",
                rf"$\theta={theta:.2f}^\circ={np.radians(theta):.4f}\ \mathrm{{rad}}$"]
        terms = "+".join(f"{q(a[i])}{q(b[i])}" for i in R)
        cs = np.clip(a @ b / (n(a) * n(b)), -1, 1)
        steps = [("Dot product.", rf"{ba}\cdot{bb}={terms}={a @ b:.4g}"),
                 ("Lengths of both vectors.", rf"\|{ba}\|={n(a):.4g},\qquad \|{bb}\|={n(b):.4g}"),
                 ("Cosine of the angle.", rf"\cos\theta=\dfrac{{{a @ b:.4g}}}{{{n(a):.4g}\times{n(b):.4g}}}={cs:.4f}"),
                 ("Take the inverse cosine.", rf"\theta=\arccos({cs:.4f})={theta:.2f}^\circ")]
    else:  # projection
        pr = (a @ b) / (b @ b) * b
        items = [A, B, arr(O, pr, GREEN, "proj_b a"), ln([pr, a])]
        text = [rf"$\mathrm{{proj}}_{{{bb}}}{ba}=\dfrac{{{ba}\cdot{bb}}}{{{bb}\cdot{bb}}}\,{bb}={f(pr)}$",
                rf"Scalar projection: $\dfrac{{{ba}\cdot{bb}}}{{\|{bb}\|}}={a @ b / n(b):.4g}$",
                "The dashed line is the part of a that is perpendicular to b."]
        fac = (a @ b) / (b @ b)
        steps = [("Dot product of a and b.", rf"{ba}\cdot{bb}={'+'.join(q(a[i]) + q(b[i]) for i in R)}={a @ b:.4g}"),
                 ("Dot product of b with itself.", rf"{bb}\cdot{bb}={'+'.join(q(b[i]) + q(b[i]) for i in R)}={b @ b:.4g}"),
                 ("Scale factor.", rf"\dfrac{{{ba}\cdot{bb}}}{{{bb}\cdot{bb}}}=\dfrac{{{a @ b:.4g}}}{{{b @ b:.4g}}}={fac:.4g}"),
                 ("Multiply b by the scale factor.", rf"\mathrm{{proj}}_{{{bb}}}{ba}={fac:.4g}{col(b)}={col(pr)}"),
                 ("Perpendicular part (the dashed line).", rf"{ba}-\mathrm{{proj}}_{{{bb}}}{ba}={col(a)}-{col(pr)}={col(a - pr)}")]

    left, right = st.columns([2, 3])
    with left:
        st.subheader("Formula and Result")
        for t in text:
            st.markdown(t)
        with st.expander("How it works"):
            st.latex(HOW[op][0])
            st.write(HOW[op][1])
        with st.expander("Step-by-step calculation", expanded=True):
            for i, (title, tex) in enumerate(steps, 1):
                st.markdown(f"**Step {i}.** {title}")
                st.latex(tex)
    with right:
        if HAS_PLOTLY:
            st.plotly_chart(draw_plotly(items, dim, op), theme=None, config={"displaylogo": False, "scrollZoom": True})
            st.caption("Scroll to zoom · drag to pan (2D) or rotate (3D) · double-click to reset.")
        else:
            fig = draw(items, dim, op)
            st.pyplot(fig)
            plt.close(fig)


# TRANSFORMATIONS
def bmatrix(M):
    rows = r" \\ ".join(" & ".join(f"{v + 0.0:.3g}" for v in row) for row in M)
    return r"\begin{bmatrix}" + rows + r"\end{bmatrix}"


def sample_image():
    im = Image.new("RGBA", (320, 240), LATTE)
    d = ImageDraw.Draw(im)
    for i in range(0, 320, 40):
        for j in range(0, 240, 40):
            if (i // 40 + j // 40) % 2 == 0:
                d.rectangle([i, j, i + 39, j + 39], fill=CORN)
    for box in ([110, 50, 140, 190], [140, 50, 210, 80], [140, 105, 190, 130]):
        d.rectangle(box, fill=SANGRIA)
    d.ellipse([220, 150, 270, 200], fill=BLUE)
    return im


def make_matrix(kind, C):
    if kind == "Rotation":
        th = np.radians(st.slider("Angle (degrees, counter-clockwise)", -180, 180, 30))
        c, s = np.cos(th), np.sin(th)
        return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    if kind == "Scaling":
        sx = st.slider("Scale factor x", 0.1, 3.0, 1.5, 0.1)
        sy = st.slider("Scale factor y", 0.1, 3.0, 1.5, 0.1)
        return np.diag([sx, sy, 1.0])
    if kind == "Reflection":
        opts = {"Across x-axis": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],
                "Across y-axis": [[-1, 0, 0], [0, 1, 0], [0, 0, 1]],
                "Through the origin": [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
                "Across the line y = x": [[0, 1, 0], [1, 0, 0], [0, 0, 1]],
                "Across the line y = −x": [[0, -1, 0], [-1, 0, 0], [0, 0, 1]]}
        return np.array(opts[st.selectbox("Reflect", list(opts))], float)
    if kind == "Shearing":
        kx = st.slider("Horizontal shear (k_x)", -1.5, 1.5, 0.5, 0.05)
        ky = st.slider("Vertical shear (k_y)", -1.5, 1.5, 0.0, 0.05)
        return np.array([[1, kx, 0], [ky, 1, 0], [0, 0, 1]])
    tx = st.slider("Translate x (pixels, right +)", -C // 2, C // 2, 80, 5)
    ty = st.slider("Translate y (pixels, up +)", -C // 2, C // 2, 40, 5)
    return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], float)


def apply(img, M):
    w, h = img.size
    C = 2 * max(w, h)
    cx = cy = C / 2
    src = Image.new("RGBA", (C, C), (0, 0, 0, 0))
    src.paste(img, ((C - w) // 2, (C - h) // 2))
    P = np.array([[1, 0, cx], [0, -1, cy], [0, 0, 1]])      # maths coords -> pixels
    Pi = np.array([[1, 0, -cx], [0, -1, cy], [0, 0, 1]])    # pixels -> maths coords
    T = (P @ np.linalg.inv(M) @ Pi)[:2].flatten()           # PIL wants the inverse mapping
    out = src.transform((C, C), Image.Transform.AFFINE, tuple(T), resample=Image.Resampling.BICUBIC)
    bg = Image.new("RGBA", (C, C), LATTE)
    d = ImageDraw.Draw(bg)
    d.line([(0, cy), (C, cy)], fill=CORN, width=1)
    d.line([(cx, 0), (cx, C)], fill=CORN, width=1)
    bg.alpha_composite(out)
    return bg.convert("RGB")


def mark_corners(im, pts, pad=0):
    """Return a copy of the image with labelled dots A-D at the given (px, py) positions.
    pad adds a margin around the image so corner dots and labels are not cut off."""
    base = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad), LATTE)
    base.paste(im, (pad, pad))
    d = ImageDraw.Draw(base)
    pts = [(x + pad, y + pad) for x, y in pts]
    cen = np.mean(pts, axis=0)
    try:
        font = ImageFont.load_default(size=16)
    except TypeError:
        font = ImageFont.load_default()
    for name, (x, y) in zip("ABCD", pts):
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=BLUE, outline=LATTE, width=2)
        v = np.array([x, y]) - cen
        v = v / (np.linalg.norm(v) or 1)                     # label sits outside the corner
        lx, ly = x + 16 * v[0], y + 16 * v[1]
        try:
            d.text((lx, ly), name, font=font, fill=BLUE, anchor="mm", stroke_width=2, stroke_fill=LATTE)
        except ValueError:                                   # bitmap font without anchor support
            d.text((lx - 4, ly - 8), name, font=font, fill=BLUE)
    return base


@st.fragment
def transformations():
    st.header("Geometric Transformations")
    up = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
    img = None
    if up:
        try:
            img = ImageOps.exif_transpose(Image.open(up)).convert("RGBA")
            img.thumbnail((320, 320))
        except Exception:
            st.error("That file could not be read as an image. Please upload a valid PNG or JPG.")
    if img is None:
        img = sample_image()
        st.caption("Showing the sample image." if up else "No image uploaded yet — showing a sample image.")
    C = 2 * max(img.size)

    kinds = ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"]
    steps = st.multiselect("Transformations (applied in the order selected)", kinds, default=["Rotation"])
    if not steps:
        st.info("Select at least one transformation to see the result.")
        return

    pf, pp = st.columns(2)
    Ms = []
    with pp:
        st.subheader("Parameters")
        for kd in steps:
            if len(steps) > 1:
                st.markdown(f"**{kd}**")
            Ms.append(make_matrix(kd, C))
    M = np.eye(3)
    for m in Ms:
        M = m @ M          # later steps multiply on the left
    with pf:
        st.subheader("Transformation matrix")
        if len(steps) > 1:
            for i, (kd, m) in enumerate(zip(steps, Ms), 1):
                st.latex(rf"M_{{{i}}}\ \text{{({kd})}}=" + bmatrix(m))
            prod = r"\cdot".join(f"M_{{{i}}}" for i in range(len(steps), 0, -1))
            st.latex(rf"M={prod}=" + bmatrix(M))
        st.latex(r"\begin{bmatrix}x'\\y'\\1\end{bmatrix} = " + bmatrix(M) +
                 r"\begin{bmatrix}x\\y\\1\end{bmatrix}")
        st.caption("Coordinates are measured from the image centre with y pointing up. A 3×3 "
                   "(homogeneous) matrix is used so that translation can also be written as a matrix.")

    out = apply(img, M)
    w, h = img.size
    corners = np.array([[-w / 2, h / 2], [w / 2, h / 2], [w / 2, -h / 2], [-w / 2, -h / 2]])   # A B C D
    new = (M @ np.c_[corners, np.ones(4)].T).T[:, :2]                                         # M * (x, y, 1)
    orig_view, out_view = img.convert("RGB"), out
    if st.checkbox("Mark corners A–D on the images", value=True):
        orig_view = mark_corners(orig_view, [(w / 2 + x, h / 2 - y) for x, y in corners], pad=26)
        out_view = mark_corners(out, [(out.width / 2 + x, out.height / 2 - y) for x, y in new])

    i1, i2 = st.columns(2)
    with i1:
        st.subheader("Original image")
        st.image(orig_view)
    with i2:
        st.subheader("Transformed image")
        st.image(out_view)
        buf = io.BytesIO()
        out.save(buf, format="PNG")            # the download is the clean image, without markers
        st.download_button("Download transformed image (PNG)", buf.getvalue(),
                           file_name="transformed.png", mime="image/png")

    fmt = lambda x, y: f"({x + 0.0:.1f}, {y + 0.0:.1f})"
    st.subheader("Corner coordinates")
    st.table({"Corner": ["A (top-left)", "B (top-right)", "C (bottom-right)", "D (bottom-left)"],
              "Original (x, y)": [fmt(*c) for c in corners],
              "Transformed (x′, y′)": [fmt(*c) for c in new]})
    st.caption("In pixels, measured from the image centre with y pointing up: (x′, y′) = M · (x, y).")


# PAGE
st.markdown(NAV_HTML, unsafe_allow_html=True)
if hasattr(st, "iframe"):          # newer Streamlit
    st.iframe(NAV_JS, height=1)
else:                              # older Streamlit
    import streamlit.components.v1 as components
    components.html(NAV_JS, height=0)
hero()

anchor("about")
eyebrow("About")
overview()

anchor("modules")
eyebrow("Modules")
st.title("Explore the Project")
st.write("Two interactive modules: perform and visualize vector operations, or transform an image with matrices.")
with st.container(key="modbox"):
    tab_vec, tab_geo = st.tabs(["Vector Operations", "Geometric Transformations"])
    with tab_vec:
        vectors()
    with tab_geo:
        transformations()

anchor("team")
eyebrow("Team")
members()


def footer():
    st.markdown(
        '<footer class="site-footer"><div class="footer-in">'
        '<div><div class="footer-brand">Group 1<span> · Linear Algebra</span></div>'
        '<p class="footer-tag">Vectors, matrices and geometric transformations, made interactive. '
        'A Linear Algebra project.</p></div>'
        '<div><div class="f-title">Navigate</div><div class="f-links">'
        '<a href="#home">Home</a><a href="#about">About</a>'
        '<a href="#modules">Modules</a><a href="#team">Our Team</a></div></div>'
        '<div><div class="f-title">Project</div><p class="f-info">'
        '<b>Course:</b> Linear Algebra<br><b>Topics:</b> Vector operations, geometric transformations<br>'
        '<b>Built with:</b> Python, Streamlit, NumPy, Plotly</p></div></div>'
        '<div class="footer-bottom"><div class="footer-bottom-in">'
        '<span>© 2026 Group 1 Linear Algebra. All rights reserved.</span>'
        '<a class="totop" href="#home">Back to top ↑</a></div></div></footer>',
        unsafe_allow_html=True)


footer()