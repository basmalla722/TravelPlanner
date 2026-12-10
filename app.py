import base64
import mimetypes
from pathlib import Path

import streamlit as st
from workflow import run_workflow

st.set_page_config(page_title="SmartTour AI", page_icon="𓋹", layout="wide")

# ---------------------------------------------------------------------
# LOCAL IMAGES
# Keep these files inside the "assets" folder next to app.py.
# ---------------------------------------------------------------------
ASSETS = Path(__file__).parent / "assets"


def data_uri(filename: str) -> str:
    """Read a local image and return a browser-ready data URI."""
    image_path = ASSETS / filename
    if not image_path.is_file():
        return ""

    mime_type, _ = mimetypes.guess_type(image_path.name)
    if not mime_type or not mime_type.startswith("image/"):
        mime_type = "image/jpeg"

    encoded = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


BACKGROUND = data_uri("background.jpg")
HERO = data_uri("hero.jpg")
PYRAMIDS = data_uri("pyramids.jpg")
NILE = data_uri("nile.jpg")
CITADEL = data_uri("salaheldincitadel.jpg")

ANKH = (
    '<svg class="ankh" viewBox="0 0 24 40" fill="none" stroke="currentColor" '
    'stroke-width="2.6" stroke-linecap="round"><ellipse cx="12" cy="9" rx="6" ry="7"/>'
    '<path d="M12 16v22M3 23h18"/></svg>'
)


def image_layer(image: str) -> str:
    """Return a CSS image layer, or no layer if the local image is missing."""
    return f'url("{image}")' if image else ""


# ---------------------------------------------------------------------
# STYLES
# ---------------------------------------------------------------------
CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Display:wght@400;600;700&family=Noto+Serif:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap');

:root{
    --papyrus:#F6EFE5;
    --papyrus2:#EDE1CB;
    --card:#FFFAF0;
    --brown:#3B2316;
    --brown2:#5A3B28;
    --gold:#C9A227;
    --gold2:#E3C463;
    --navy:#10263E;
    --rust:#A5441C;
    --line:rgba(201,162,39,.55);
    --display:'Noto Serif Display','Noto Serif',Georgia,serif;
    --body:'Noto Serif',Georgia,serif;
}

.stApp{
    background-color:var(--papyrus);
    color:var(--brown2);
    font-family:var(--body);
    font-size:18px;
    __BACKGROUND_STYLE__
    background-size:cover;
    background-attachment:fixed;
    background-position:center top;
}
html,body,[class*="st-"],.stMarkdown p{font-family:var(--body);}
.block-container{max-width:1280px;padding:1.4rem 2rem 3rem;}
[data-testid="stHeader"]{background:transparent;}
#MainMenu,footer{visibility:hidden;}
p,li,label,span{color:var(--brown2);}
h1,h2,h3,h4{font-family:var(--display)!important;color:var(--brown)!important;}

.topbar{display:flex;justify-content:space-between;align-items:center;padding:6px 4px 18px;}
.brand{display:flex;align-items:center;gap:14px;font-family:var(--display);font-size:38px;font-weight:600;color:var(--brown);}
.brand span{color:var(--gold);}
.ankh{width:20px;height:34px;color:var(--gold);flex:none;}
.tagline{font-size:14px;letter-spacing:.28em;text-transform:uppercase;color:var(--brown2);font-weight:600;}

.hero{
    position:relative;
    overflow:hidden;
    border-radius:10px 56px 10px 56px;
    border:2px solid var(--gold);
    min-height:620px;
    display:flex;
    align-items:center;
    padding:70px 72px;
    __HERO_STYLE__
    background-size:cover;
    background-position:center;
    box-shadow:0 30px 70px rgba(59,35,22,.35);
}
.hero::after{content:"";position:absolute;inset:14px;border:1px solid rgba(227,196,99,.45);border-radius:6px 44px 6px 44px;pointer-events:none;}
.hero-in{position:relative;max-width:700px;z-index:2;}
.eyebrow{color:var(--gold);font-size:15px;font-weight:700;letter-spacing:.32em;text-transform:uppercase;}
.hero .eyebrow{display:flex;align-items:center;gap:14px;}
.hero .eyebrow::before{content:"";width:46px;height:2px;background:var(--gold);}
.hero-title{font-family:var(--display);font-weight:600;font-size:clamp(50px,6.6vw,96px);line-height:1.02;color:#FFF9EF;margin:22px 0;text-shadow:0 3px 18px rgba(0,0,0,.55);}
.hero-title em{font-style:normal;color:var(--gold2);display:block;}
.hero-desc{font-size:21px;line-height:1.75;color:#FFF4DF!important;max-width:600px;text-shadow:0 2px 10px rgba(0,0,0,.75);}
.cta{display:inline-block;margin-top:30px;padding:17px 38px;border-radius:999px;background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy)!important;font-weight:700;font-size:18px;letter-spacing:.06em;text-decoration:none!important;box-shadow:0 12px 30px rgba(0,0,0,.35);}
.hero-chips{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px;}
.hero-chips span{border:1.5px solid rgba(227,196,99,.7);color:#F6EFE5!important;padding:8px 18px;border-radius:999px;font-size:15px;background:rgba(16,38,62,.45);}

.orn{display:flex;align-items:center;gap:18px;margin:64px auto 8px;max-width:420px;color:var(--gold);}
.orn i{flex:1;height:1.5px;background:linear-gradient(90deg,transparent,var(--gold),transparent);}
.orn .ankh{width:16px;height:27px;}
.sec{text-align:center;margin-bottom:34px;}
.sec .eyebrow{color:var(--rust);}
.sec h2{font-size:clamp(36px,4.2vw,56px);margin:10px 0;line-height:1.1;}
.sec p{font-size:20px;color:var(--brown2);max-width:640px;margin:0 auto;line-height:1.7;}

.fcard{
    transition:transform .28s ease, box-shadow .28s ease, border-color .28s ease;
}
.fcard:hover{
    transform:translateY(-8px);
    box-shadow:0 24px 48px rgba(59,35,22,.18);
    border-color:rgba(201,162,39,.9);
}

.features{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;}
.fcard{background:var(--card);border:1.5px solid var(--line);border-top:6px solid var(--gold);border-radius:10px 34px 10px 34px;padding:34px 32px 36px;box-shadow:0 14px 34px rgba(59,35,22,.10);}
.fnum{font-family:var(--display);font-size:64px;line-height:1;color:var(--gold);font-weight:600;}
.fcard .eyebrow{color:var(--rust);font-size:13px;margin-top:10px;}
.fcard h3{font-size:30px;margin:8px 0 10px;}
.fcard p{font-size:18px;line-height:1.75;margin:0;}

.gallery{display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:280px 280px;gap:22px;}
.tile{position:relative;overflow:hidden;border-radius:10px 34px 10px 34px;border:2px solid var(--gold);display:flex;align-items:flex-end;min-height:240px;background:linear-gradient(135deg,#5A3B28,#10263E);box-shadow:0 18px 40px rgba(59,35,22,.25);}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;display:block;}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(25,12,6,.35),transparent 65%);pointer-events:none;}
.tile.big{grid-row:span 2;}
.tile .cap{position:relative;z-index:2;width:100%;padding:60px 26px 22px;background:linear-gradient(to top,rgba(25,12,6,.92),transparent);}
.tile .cap small{display:block;color:var(--gold2);font-size:13px;letter-spacing:.3em;text-transform:uppercase;font-weight:700;}
.tile .cap b{display:block;font-family:var(--display);font-weight:600;font-size:30px;color:#F6EFE5;margin-top:4px;}

.st-key-formband{
    border-radius:10px 56px 10px 56px;
    border:2px solid var(--gold);
    padding:62px 56px 56px;
    margin-top:70px;
    /* Lighter warm papyrus background instead of the dark navy/brown band */
    background:linear-gradient(135deg,#F3E7D2,#E8D5B8);
    box-shadow:0 30px 70px rgba(59,35,22,.16);
}
.band-head{text-align:center;margin-bottom:34px;}
.band-head .eyebrow{color:#9B7020!important;}
.band-head h2{color:var(--brown)!important;font-size:clamp(38px,4.6vw,62px);margin:10px 0;}
.band-head p{color:var(--brown2)!important;font-size:20px;max-width:620px;margin:0 auto;line-height:1.7;}

div[data-testid="stForm"]{
    background:var(--card)!important;
    border:2px solid var(--gold)!important;
    border-radius:8px 40px 8px 40px!important;
    padding:44px 46px 40px!important;
    max-width:980px;
    margin:0 auto;
    box-shadow:0 0 0 7px rgba(201,162,39,.22),0 40px 90px rgba(0,0,0,.18)!important;
}
.pass-head{display:flex;align-items:center;justify-content:space-between;border-bottom:1.5px dashed var(--line);padding-bottom:16px;margin-bottom:6px;}
.pass-head b{font-family:var(--display);font-size:30px;color:var(--brown);font-weight:600;}
.pass-head span{font-size:13px;letter-spacing:.28em;color:var(--rust);font-weight:700;text-transform:uppercase;}
.pass-sub{font-family:var(--display);font-size:25px;color:var(--brown);margin:22px 0 4px;display:flex;align-items:center;gap:12px;}
.pass-sub::after{content:"";flex:1;height:1.5px;background:var(--line);}

.stTextInput label,.stNumberInput label,[data-testid="stWidgetLabel"] p{color:var(--brown)!important;font-weight:600!important;font-size:18px!important;}
.stTextInput input,.stNumberInput input{background:#fff!important;color:var(--brown)!important;font-size:19px!important;border:2px solid #E3D1A9!important;border-radius:12px!important;padding:12px 14px!important;}
.stTextInput input:focus,.stNumberInput input:focus{border-color:var(--gold)!important;box-shadow:0 0 0 4px rgba(201,162,39,.25)!important;}

/* ===== Interests checkboxes: keep the box light and the check gold ===== */
.st-key-formband [data-testid="stCheckbox"] input[type="checkbox"] {
    accent-color: #C9A227 !important;
    color-scheme: light !important;
}
.st-key-formband [data-testid="stCheckbox"] label,
.st-key-formband [data-testid="stCheckbox"] label p {
    color: var(--brown) !important;
}

/* ===== Interests tabs background colors: change them HERE ===== */
.st-key-formband{
    --pill-bg: #FFF9EF;          /* inactive tab background */
    --pill-bg-active: #E3C463;   /* selected tab background */
}

/* Interests tabs: force a light cream appearance */
.st-key-formband [data-testid="stPills"] button,
.st-key-formband div[data-testid="stPills"] button,
.st-key-formband button[data-testid*="pills"],
.st-key-formband button[data-testid*="Pills"] {
    background: var(--pill-bg) !important;
    background-color: var(--pill-bg) !important;
    color: #9A8064 !important;
    border: 1.5px solid #E8D8B7 !important;
    border-radius: 999px !important;
    box-shadow: none !important;
    transition: transform .22s ease, box-shadow .22s ease,
                border-color .22s ease, background-color .22s ease !important;
}
.st-key-formband [data-testid="stPills"] button p,
.st-key-formband button[data-testid*="pills"] p,
.st-key-formband button[data-testid*="Pills"] p {
    color: #9A8064 !important;
}

/* Selected interest remains gold */
.st-key-formband [data-testid="stPills"] button[aria-pressed="true"],
.st-key-formband button[data-testid*="pillsActive"],
.st-key-formband button[data-testid*="PillsActive"] {
    background: var(--pill-bg-active) !important;
    background-color: var(--pill-bg-active) !important;
    border-color: #C9A227 !important;
}
.st-key-formband [data-testid="stPills"] button[aria-pressed="true"] p,
.st-key-formband button[data-testid*="pillsActive"] p,
.st-key-formband button[data-testid*="PillsActive"] p {
    color: #6B4A33 !important;
}

/* Keep interest tabs visually unchanged on hover */
.st-key-formband [data-testid="stPills"] button:hover,
.st-key-formband button[data-testid*="pills"]:hover,
.st-key-formband button[data-testid*="Pills"]:hover {
    transform: none !important;
    box-shadow: none !important;
    filter: none !important;
    border-color: #E8D8B7 !important;
}

/* Inactive tabs keep the same light cream color on hover */
.st-key-formband [data-testid="stPills"] button:not([aria-pressed="true"]):hover,
.st-key-formband button[data-testid*="pills"]:not([aria-pressed="true"]):hover,
.st-key-formband button[data-testid*="Pills"]:not([aria-pressed="true"]):hover {
    background: var(--pill-bg) !important;
    background-color: var(--pill-bg) !important;
    color: #9A8064 !important;
}

/* Selected tab stays gold on hover */
.st-key-formband [data-testid="stPills"] button[aria-pressed="true"]:hover,
.st-key-formband button[data-testid*="pillsActive"]:hover,
.st-key-formband button[data-testid*="PillsActive"]:hover {
    background: var(--pill-bg-active) !important;
    background-color: var(--pill-bg-active) !important;
    border-color: #C9A227 !important;
}

/* Newer Streamlit versions render the interest tabs as button[data-variant="pills"]
   (selected = [data-selected]); older ones use data-testid / kind. Cover all of them. */
.st-key-formband button[data-variant="pills"],
.st-key-formband button[kind="pills"],
.st-key-formband [data-testid="stPills"] button {
    background: var(--pill-bg) !important;
    background-color: var(--pill-bg) !important;
    border: 1.5px solid #E8D8B7 !important;
    border-radius: 999px !important;
    box-shadow: none !important;
    transition: transform .22s ease, box-shadow .22s ease,
                border-color .22s ease, background-color .22s ease !important;
}
.st-key-formband button[data-variant="pills"] *,
.st-key-formband button[kind="pills"] *,
.st-key-formband [data-testid="stPills"] button * {
    color: #9A8064 !important;
}
.st-key-formband button[data-variant="pills"][data-selected],
.st-key-formband button[data-variant="pills"][aria-pressed="true"],
.st-key-formband button[data-variant="pills"][aria-checked="true"],
.st-key-formband button[kind="pillsActive"] {
    background: var(--pill-bg-active) !important;
    background-color: var(--pill-bg-active) !important;
    border-color: #C9A227 !important;
}
.st-key-formband button[data-variant="pills"][data-selected] *,
.st-key-formband button[data-variant="pills"][aria-pressed="true"] *,
.st-key-formband button[data-variant="pills"][aria-checked="true"] *,
.st-key-formband button[kind="pillsActive"] * {
    color: #6B4A33 !important;
}
/* hover: keep same background, no lift on tabs */
.st-key-formband button[data-variant="pills"]:not([data-selected]):not([aria-pressed="true"]):not([aria-checked="true"]):hover {
    background: var(--pill-bg) !important;
    background-color: var(--pill-bg) !important;
    transform: none !important;
}

/* Keep the hero fixed; animate its CTA and chips only */
.hero { transform: none !important; }
.hero .cta,
.hero .hero-chips span {
    transition: transform .24s ease, box-shadow .24s ease, filter .24s ease;
}
.hero .cta:hover,
.hero .hero-chips span:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 28px rgba(0,0,0,.28);
    filter: brightness(1.06);
}

/* Lift the three feature cards */
.fcard {
    transition: transform .28s ease, box-shadow .28s ease, border-color .28s ease;
}
.fcard:hover {
    transform: translateY(-8px);
    box-shadow: 0 24px 48px rgba(59,35,22,.18);
    border-color: rgba(201,162,39,.9);
}

/* Give the three gallery image tiles the same hover lift */
.tile {
    transition: transform .28s ease, box-shadow .28s ease, border-color .28s ease;
}
.tile:hover {
    transform: translateY(-8px);
    box-shadow: 0 26px 50px rgba(59,35,22,.30);
    border-color: var(--gold2);
}
.tile img {
    transition: transform .4s ease, filter .4s ease;
}
.tile:hover img {
    transform: scale(1.04);
    filter: brightness(1.04);
}

div[data-testid="stFormSubmitButton"] button{background:linear-gradient(135deg,var(--gold2),var(--gold))!important;color:var(--navy)!important;border:none!important;border-radius:999px!important;height:68px!important;box-shadow:0 14px 30px rgba(201,162,39,.45);}
div[data-testid="stFormSubmitButton"] button p{font-size:21px!important;font-weight:700!important;letter-spacing:.08em;color:var(--navy)!important;}
div[data-testid="stFormSubmitButton"] button{
    transition: transform .24s ease, box-shadow .24s ease, filter .24s ease !important;
}
div[data-testid="stFormSubmitButton"] button:hover{
    transform: translateY(-5px) !important;
    box-shadow: 0 14px 28px rgba(0,0,0,.28) !important;
    filter: brightness(1.06) !important;
}
.stAlert{border-radius:14px;font-size:18px;}
hr{border-color:var(--line)!important;}
.footer{text-align:center;padding:50px 0 20px;}
.footer .brand{justify-content:center;}
.footer p{font-size:17px;letter-spacing:.18em;text-transform:uppercase;color:var(--brown2);margin-top:8px;}

@media(max-width:900px){
    .features{grid-template-columns:1fr;}
    .gallery{grid-template-columns:1fr;grid-template-rows:280px 240px 240px;}
    .tile.big{grid-row:auto;}
    .hero{padding:44px 28px;min-height:520px;}
    .st-key-formband{padding:36px 14px;}
    div[data-testid="stForm"]{padding:26px 18px!important;}
    .topbar .tagline{display:none;}
}
</style>"""


background_layers = ["linear-gradient(rgba(246,239,229,.48),rgba(237,225,203,.62))"]
if BACKGROUND:
    background_layers.append(image_layer(BACKGROUND))
background_style = "background-image:" + ",".join(background_layers) + ";"

hero_layers = ["linear-gradient(100deg,rgba(18,9,4,.88) 0%,rgba(25,13,7,.76) 58%,rgba(25,13,7,.42) 100%)"]
if HERO:
    hero_layers.append(image_layer(HERO))
hero_style = "background-image:" + ",".join(hero_layers) + ";"

CSS = CSS.replace("__BACKGROUND_STYLE__", background_style).replace("__HERO_STYLE__", hero_style)
st.markdown(CSS, unsafe_allow_html=True)


def html(block: str):
    st.markdown("\n".join(line.strip() for line in block.strip().splitlines()), unsafe_allow_html=True)


def tile(image: str, title: str, tag: str, big: bool = False) -> str:
    tile_class = "tile big" if big else "tile"
    photo = f'<img src="{image}" alt="{title}">' if image else ""
    return (
        f'<div class="{tile_class}">'
        f'{photo}'
        f'<div class="cap"><small>{tag}</small><b>{title}</b></div></div>'
    )


# ---------------------------------------------------------------------
# HEADER + HERO
# ---------------------------------------------------------------------
html(f"""<div class="topbar">
<div class="brand">{ANKH}<div>SmartTour <span>AI</span></div></div>
<div class="tagline">Discover Egypt · Your way</div>
</div>
<div class="hero"><div class="hero-in">
<div class="eyebrow">Explore · Dream · Discover</div>
<div class="hero-title">Egypt is a story.<em>Make it yours.</em></div>
<p class="hero-desc">From the Pyramids of Giza to the temples of Luxor, let SmartTour AI design a journey around your interests, your budget and your own pace.</p>
<a class="cta" href="#plan">Create my journey &nbsp;→</a>
<div class="hero-chips"><span>Ancient wonders</span><span>Hidden gems</span><span>Planned for you</span></div>
</div></div>""")

# ---------------------------------------------------------------------
# FEATURES
# ---------------------------------------------------------------------
html(f"""<div class="orn"><i></i>{ANKH}<i></i></div>
<div class="sec">
<div class="eyebrow">A better way to travel</div>
<h2>Your trip, thoughtfully planned.</h2>
<p>A personalized travel plan, without the endless searching.</p>
</div>
<div class="features">
<div class="fcard"><div class="fnum">01</div><div class="eyebrow">Discover</div><h3>Explore destinations</h3><p>Find landmarks, museums and experiences that match what you love.</p></div>
<div class="fcard"><div class="fnum">02</div><div class="eyebrow">Personalize</div><h3>Travel your way</h3><p>Shape the trip around your budget, duration and favorite activities.</p></div>
<div class="fcard"><div class="fnum">03</div><div class="eyebrow">Organize</div><h3>A plan made for you</h3><p>Get your activities and itinerary organized into one clear travel plan.</p></div>
</div>""")

# ---------------------------------------------------------------------
# LOCAL PHOTO GALLERY
# ---------------------------------------------------------------------
html(f"""<div class="orn"><i></i>{ANKH}<i></i></div>
<div class="sec">
<div class="eyebrow">Inspiration</div>
<h2>A glimpse of Egypt.</h2>
<p>Thousands of years of stories, waiting along the Nile.</p>
</div>
<div class="gallery">
{tile(PYRAMIDS, "The timeless Pyramids", "Giza", big=True)}
{tile(NILE, "The beauty of the Nile", "River &amp; sunsets")}
{tile(CITADEL, "The Citadel of Salah El-Din", "Cairo")}
</div>""")

# ---------------------------------------------------------------------
# TRIP FORM
# ---------------------------------------------------------------------
INTERESTS = [
    "History & Culture", "Nature", "Adventure", "Shopping",
    "Food & Restaurants", "Relaxation", "Museums", "Nightlife", "Beaches",
]

with st.container(key="formband"):
    html("""<div id="plan"></div>
<div class="band-head">
<div class="eyebrow">Let's start planning</div>
<h2>Create your journey.</h2>
<p>Share your travel preferences and let AI do the planning.</p>
</div>""")

    with st.form("travel_form"):
        html(f"""<div class="pass-head"><b>{ANKH} &nbsp;Journey Passport</b><span>SmartTour AI</span></div>
<div class="pass-sub">Your travel details</div>""")

        col1, col2 = st.columns(2, gap="large")
        with col1:
            destination = st.text_input("Destination", placeholder="e.g. Luxor, Cairo, Aswan")
            duration = st.number_input("Duration (days)", min_value=1, max_value=60, value=5, step=1)
        with col2:
            email = st.text_input("Email address", placeholder="name@example.com")
            budget = st.number_input("Budget (EGP)", min_value=0.0, value=10000.0, step=500.0)

        html('<div class="pass-sub">Your interests</div>')
        st.caption("Choose your preferred experiences")
        selected_interests = []
        interest_cols = st.columns(3)
        for i, interest in enumerate(INTERESTS):
            with interest_cols[i % 3]:
                if st.checkbox(interest, key=f"interest_{i}"):
                    selected_interests.append(interest)

        submitted = st.form_submit_button("✧ Create My Journey", use_container_width=True)


# ---------------------------------------------------------------------
# WORKFLOW - preserve the exact keys expected by processing.py
# ---------------------------------------------------------------------
if submitted:
    if not destination.strip():
        st.warning("Please enter your destination.")
    elif not email.strip() or "@" not in email:
        st.warning("Please enter a valid email address.")
    else:
        interests_text = ", ".join(selected_interests) if selected_interests else "general sightseeing"
        form_data = {
            "Destination": destination.strip(),
            "Duration (Days)": int(duration),
            "Budget (EGP)": float(budget),
            "Interests": interests_text,
            "User Email": email.strip(),
        }

        try:
            with st.spinner("Crafting your journey..."):
                result = run_workflow(form_data)

            st.markdown("""
<div style="
    background-color: #2E9084;
    color: #F5EBDD;
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    font-weight: bold;
">
    Your travel plan is ready!
</div>
""", unsafe_allow_html=True)
            if isinstance(result, dict):
                for warning in result.get("warnings", []):  
                    st.warning(warning) 
                itinerary_html = result.get("html", "")
                plain_text = result.get("plain_text", "")
                if itinerary_html:
                    html(
                        '<div class="orn"><i></i>' + ANKH + '<i></i></div>'
                        '<div class="sec"><div class="eyebrow">Your plan</div>'
                        '<h2>Your travel itinerary.</h2></div>'
                    )
                    st.components.v1.html(itinerary_html, height=1000, scrolling=True)
                elif plain_text:
                    st.markdown(plain_text)
                else:
                    st.write(result)
            else:
                st.write(result)
        except Exception as error:
            st.error(f"Something went wrong: {error}")


# ---------------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------------
html(f"""<div class="footer">
<div class="orn" style="margin-top:20px"><i></i>{ANKH}<i></i></div>
<div class="brand">SmartTour <span>AI</span></div>
<p>Discover Egypt · Travel your way</p>
</div>""")

# Show a clear warning if one of the local image files is missing.
missing_images = [
    name for name, image in [
        ("background.jpg", BACKGROUND),
        ("hero.jpg", HERO),
        ("pyramids.jpg", PYRAMIDS),
        ("nile.jpg", NILE),
        ("salaheldincitadel.jpg", CITADEL),
    ] if not image
]
if missing_images:
    st.warning("Some local images were not found in the assets folder: " + ", ".join(missing_images))
