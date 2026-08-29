"""
VB-SPAE Hub — Demo v2
Dark mode, news, SOP countdown, new joiner guide, and more.
No login, no database. All data in session state.
"""
import streamlit as st
import html
from datetime import date, timedelta, datetime

APP_NAME = "VB-SPAE Hub"
APP_FULL = "Volvo Buses — Service and Parts Assortment Engineering"

ROLES = [
    "Service Engineer (SE)",
    "Spare Part Engineer (SPE)",
    "Technical Information Engineer (TIE)",
    "Spare Part Information Engineer (SPIE)",
    "Required Parts Engineer (RPE)",
]
ROLE_SHORT = {r: r.split("(")[-1].rstrip(")").strip() for r in ROLES}

AVAILABILITY_OPTIONS = [
    ("🏢", "In Office"),
    ("🏠", "Working from Home"),
    ("🚗", "Site Visit"),
    ("📅", "Training"),
    ("🏖️", "Leave"),
    ("🤒", "Sick"),
    ("❓", "Unknown"),
]

STATUS_COLORS = {
    "In Office":         "rgba(16,185,129,0.15)",
    "Working from Home": "rgba(59,130,246,0.15)",
    "Site Visit":        "rgba(245,158,11,0.15)",
    "Training":          "rgba(139,92,246,0.15)",
    "Leave":             "rgba(236,72,153,0.15)",
    "Sick":              "rgba(239,68,68,0.15)",
    "Unknown":           "rgba(100,116,139,0.10)",
}
STATUS_ORDER = ["In Office","Working from Home","Site Visit","Training","Leave","Sick","Unknown"]

def esc(s): return html.escape(str(s))
def short(role): return ROLE_SHORT.get(role, role)

# ── Demo data ──────────────────────────────────────────────────────────────
DEMO_TEAM = [
    {"name":"Alex",   "role":"Service Engineer (SE)",                 "emoji":"🏢","label":"In Office",        "note":"Arendal",       "until":str(date.today())},
    {"name":"Jordan", "role":"Spare Part Engineer (SPE)",             "emoji":"🏠","label":"Working from Home", "note":"",              "until":str(date.today())},
    {"name":"Morgan", "role":"Technical Information Engineer (TIE)",  "emoji":"🚗","label":"Site Visit",        "note":"Customer GOT",  "until":str(date.today())},
    {"name":"Taylor", "role":"Spare Part Information Engineer (SPIE)","emoji":"📅","label":"Training",          "note":"Navigator",     "until":str(date.today())},
    {"name":"Riley",  "role":"Required Parts Engineer (RPE)",         "emoji":"🏢","label":"In Office",         "note":"",              "until":str(date.today())},
    {"name":"Casey",  "role":"Service Engineer (SE)",                 "emoji":"🏖️","label":"Leave",            "note":"Back Monday",   "until":str(date.today()+timedelta(days=3))},
]

DEMO_NEWS = [
    {"date":str(date.today()),                "title":"VB-SPAE Hub launched 🚌","body":"The new team hub is live! Update your availability in the sidebar and explore all features.","tag":"📢 Announcement"},
    {"date":str(date.today()-timedelta(days=2)),"title":"New parts database access","body":"All RPE and SPE team members now have access to the updated parts database. Contact IT if you have login issues.","tag":"🔧 IT"},
    {"date":str(date.today()-timedelta(days=5)),"title":"PQE training session recap","body":"Thanks to everyone who joined the PQE review session. Slides are available in the TIE Team Notes section.","tag":"📚 Training"},
    {"date":str(date.today()-timedelta(days=9)),"title":"Q2 planning kick-off","body":"Q2 planning starts next week. Team leads please prepare capacity overview for the department meeting.","tag":"📅 Planning"},
]

DEMO_PROJECTS = [
    {"name":"Bus X100 — Next Gen City Bus",  "sop":str(date.today()+timedelta(days=127)), "phase":"Development", "owner":"SE Team",  "status":"On track"},
    {"name":"Bus E200 — Electric Articulated","sop":str(date.today()+timedelta(days=43)),  "phase":"Validation",  "owner":"SPE Team", "status":"At risk"},
    {"name":"Bus M50 — Midibus Refresh",     "sop":str(date.today()+timedelta(days=312)), "phase":"Concept",     "owner":"TIE Team", "status":"On track"},
    {"name":"Legacy B12 — EoP Preparation", "sop":str(date.today()-timedelta(days=14)),   "phase":"EoP",         "owner":"RPE Team", "status":"Complete"},
]

DEMO_NEW_JOINER_INFO = {
    "Your buddy": "Your buddy is your go-to person for the first 3 months. Don't hesitate to ask — no question is too small.",
    "IT access": "Raise all IT access requests via ServiceNow. Standard access takes 1-2 days, elevated access up to 5 days.",
    "Time reporting": "Report time weekly in the time reporting system. Use the WBS codes in the Time Reporting tab.",
    "Navigator": "All mandatory training is in Navigator. Complete the onboarding path assigned to your role within the first month.",
    "Key systems": "GRIPS (service docs), VST (standard times), Parts Portal (spare parts), ServiceNow (IT & requests).",
    "Dress code": "Business casual. Safety shoes required in workshop/production areas.",
    "Lunch": "Canteen is on the ground floor, open 11:00-13:00. There is also a coffee station on every floor.",
    "Parking": "Register your car plate at reception. Free parking in Garage B with access code (see Buildings & Access).",
}

DEMO_POLLS = [
    {"q":"How would you rate your onboarding so far?",
     "opts":["⭐ 1 - Poor","⭐⭐ 2","⭐⭐⭐ 3","⭐⭐⭐⭐ 4","⭐⭐⭐⭐⭐ 5 - Excellent"]},
    {"q":"Which tool do you use most daily?",
     "opts":["GRIPS","VST","Parts Portal","ServiceNow","Teams"]},
]

DEFAULT_CHECKLIST = {
    "SE":   [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",           "tip":"IT helpdesk or your buddy"},
        {"phase":"Day 1",   "task":"Meet your buddy and team",             "tip":"Introduce yourself in Teams"},
        {"phase":"Day 1",   "task":"Get building access card",             "tip":"Contact reception on arrival"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training", "tip":"Check your Navigator learning plan"},
        {"phase":"Week 1",  "task":"Shadow first service case",            "tip":"Ask your buddy to include you"},
        {"phase":"Week 1",  "task":"Set up WBS time reporting",            "tip":"See Time Reporting tab for codes"},
        {"phase":"Month 1", "task":"Complete SE onboarding modules",       "tip":"In Navigator learning system"},
        {"phase":"Month 1", "task":"First independent case review",        "tip":"Have buddy review your work"},
        {"phase":"Month 3", "task":"Complete SE knowledge quiz",           "tip":"Under Quiz tab"},
    ],
    "SPE":  [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",           "tip":"IT helpdesk or buddy"},
        {"phase":"Day 1",   "task":"Meet your buddy and team",             "tip":"Introduce yourself in Teams"},
        {"phase":"Week 1",  "task":"Get access to parts systems",          "tip":"Raise IT access request"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training", "tip":"Check Navigator learning plan"},
        {"phase":"Month 1", "task":"Complete SPE onboarding modules",      "tip":"In Navigator"},
        {"phase":"Month 1", "task":"First parts analysis review",          "tip":"Buddy to review"},
    ],
    "TIE":  [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",           "tip":"IT helpdesk or buddy"},
        {"phase":"Day 1",   "task":"Get GRIPS/authoring tool access",      "tip":"Raise IT access request"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training", "tip":"Check Navigator learning plan"},
        {"phase":"Week 1",  "task":"Shadow TIE peer review process",       "tip":"Ask buddy to include you"},
        {"phase":"Month 1", "task":"Complete TIE authoring modules",       "tip":"In Navigator"},
        {"phase":"Month 1", "task":"First PQE review with buddy",          "tip":"Use PQE & Review tab"},
    ],
    "SPIE": [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",           "tip":"IT helpdesk or buddy"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training", "tip":"Check Navigator learning plan"},
        {"phase":"Week 1",  "task":"Get access to parts info systems",     "tip":"Raise IT access request"},
        {"phase":"Month 1", "task":"Complete SPIE onboarding modules",     "tip":"In Navigator"},
    ],
    "RPE":  [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",           "tip":"IT helpdesk or buddy"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training", "tip":"Check Navigator learning plan"},
        {"phase":"Week 1",  "task":"Get access to parts databases",        "tip":"Raise IT access request"},
        {"phase":"Month 1", "task":"Complete RPE onboarding modules",      "tip":"In Navigator"},
        {"phase":"Month 1", "task":"First required parts validation",      "tip":"Buddy to review"},
    ],
}

DEFAULT_WBS = [
    {"code":"T10-00001-BUS-01","project":"Bus Service Engineering",   "category":"SE",   "description":"Billable"},
    {"code":"T10-00002-BUS-01","project":"Bus Spare Parts Engineering","category":"SPE",  "description":"Billable"},
    {"code":"T10-00003-BUS-01","project":"Technical Information",     "category":"TIE",  "description":"Billable"},
    {"code":"T10-00004-BUS-01","project":"Spare Parts Information",   "category":"SPIE", "description":"Billable"},
    {"code":"T10-00005-BUS-01","project":"Required Parts Engineering","category":"RPE",  "description":"Billable"},
    {"code":"T00-INTERNAL-001","project":"Internal meetings",         "category":"All",  "description":"Non-billable"},
    {"code":"T00-TRAINING-001","project":"Training & development",    "category":"All",  "description":"Non-billable"},
    {"code":"T00-ADMIN-0001", "project":"Admin & planning",           "category":"All",  "description":"Non-billable"},
]

DEFAULT_LINKS = {
    "Common": {"Navigator":"https://navigator.volvo.com","ServiceNow":"https://volvo.service-now.com","Teams":"https://teams.microsoft.com","Outlook":"https://outlook.office.com"},
    "SE":   {"GRIPS SE":"https://grips.volvo.com","VST":"https://vst.volvo.com"},
    "SPE":  {"Parts Portal":"https://parts.volvo.com"},
    "TIE":  {"GRIPS TI":"https://grips.volvo.com","Acrolinx":"https://acrolinx.volvo.com"},
    "SPIE": {"Parts Info System":"https://parts.volvo.com"},
    "RPE":  {"Parts Database":"https://parts.volvo.com"},
}

DEFAULT_GLOSSARY = {
    "PQE":"Peer Quality Review — review process for service instructions",
    "VST":"Volvo Standard Time — time estimate for service operations",
    "GRIPS":"Global Repair Information Publishing System",
    "TR":"Technical Reference — specification document for service instructions",
    "BOM":"Bill of Materials — complete list of parts required for a product",
    "SOP":"Start of Production",
    "EoP":"End of Production",
    "WFH":"Working from Home",
}

DEFAULT_ACRONYMS = {
    "SE":"Service Engineer","SPE":"Spare Part Engineer",
    "TIE":"Technical Information Engineer","SPIE":"Spare Part Information Engineer",
    "RPE":"Required Parts Engineer","VB":"Volvo Buses","GOT":"Gothenburg",
    "AMT":"After-Market & Technology","SoP":"Start of Production","EoP":"End of Production",
}

DEFAULT_BUILDING_ACCESS = {
    "Gothenburg — Buses HQ": [
        {"name":"Main Entrance",    "code":"1234","note":"Valid Mon-Fri 07:00-18:00"},
        {"name":"Parking Garage B", "code":"5678","note":"Valid all hours with access card"},
    ],
    "Gothenburg — Arendal": [
        {"name":"Main Gate ARL",     "code":"2345","note":""},
        {"name":"East entrance ARHK","code":"3456","note":""},
    ],
}

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG + DARK MODE
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(page_title=APP_NAME, page_icon="🚌", layout="wide",
                   initial_sidebar_state="expanded")

# Force dark mode via CSS override
st.markdown("""
<style>
    /* Force dark theme */
    [data-testid="stAppViewContainer"],
    [data-testid="stSidebar"],
    [data-testid="stHeader"] {
        background-color: #0f1117 !important;
        color: #fafafa !important;
    }
    [data-testid="stSidebar"] { background-color: #1a1d27 !important; }
    .stMarkdown, .stText, p, h1, h2, h3, label { color: #fafafa !important; }
    .stTextInput > div > div > input,
    .stSelectbox > div > div,
    .stRadio > div { background-color: #262730 !important; color: #fafafa !important; }
    .stContainer { background-color: #1a1d27 !important; }
    [data-testid="stMetricValue"] { color: #fafafa !important; }
    div[data-testid="stExpander"] { background-color: #1a1d27 !important; }
    .stAlert { background-color: #262730 !important; }
    div[data-baseweb="tab-list"] { background-color: #1a1d27 !important; }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #1a1d27; }
    ::-webkit-scrollbar-thumb { background: #3d4166; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SESSION INIT
# ─────────────────────────────────────────────────────────────────────────────
DEFAULTS = {
    "wizard_done": False,
    "user_role":   ROLES[0],
    "user_mode":   "experienced",
    "nickname":    "",
    "availability":{"emoji":"🏢","label":"In Office","note":"","until":str(date.today())},
    "checklist_progress": {},
    "poll_votes":   {},
    "team":         [dict(m) for m in DEMO_TEAM],
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────────────────────────────────────
# WIZARD
# ─────────────────────────────────────────────────────────────────────────────
if not st.session_state["wizard_done"]:
    st.markdown(f"""
        <div style="max-width:580px;margin:60px auto 0;text-align:center;">
            <div style="font-size:3.5rem;">🚌</div>
            <h1 style="font-size:2rem;font-weight:800;margin:8px 0 4px;color:#fafafa;">{APP_NAME}</h1>
            <p style="color:#9ca3af;margin-bottom:20px;">{APP_FULL}</p>
            <div style="background:#1f2937;border:1px solid #374151;border-radius:10px;padding:10px 16px;font-size:0.85rem;color:#9ca3af;margin-bottom:24px;">
                🚧 Demo mode — no login or database needed
            </div>
        </div>
    """, unsafe_allow_html=True)
    col = st.columns([1,2,1])[1]
    with col:
        with st.container(border=True):
            nickname = st.text_input("Your name / nickname", placeholder="e.g. Alex")
            role     = st.selectbox("Your role", ROLES)
            mode     = st.radio("I am a...",
                ["🆕 New joiner — I just joined the team",
                 "⚡ Experienced — I've been here a while"],
                index=1, label_visibility="collapsed")
            if st.button("🚀 Enter app", use_container_width=True, type="primary"):
                me   = {"name":nickname.strip() or "Me","role":role,
                        "emoji":"🏢","label":"In Office","note":"","until":str(date.today())}
                team = [m for m in st.session_state["team"] if m["name"] != (nickname.strip() or "Me")]
                team.insert(0, me)
                st.session_state.update({
                    "wizard_done": True,
                    "user_role":   role,
                    "user_mode":   "experienced" if mode.startswith("⚡") else "new_joiner",
                    "nickname":    nickname.strip(),
                    "team":        team,
                    "availability":{"emoji":"🏢","label":"In Office","note":"","until":str(date.today())},
                })
                st.rerun()
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
_role  = st.session_state["user_role"]
_rs    = short(_role)
_mode  = st.session_state["user_mode"]
_nick  = st.session_state["nickname"] or _rs
_avail = st.session_state["availability"]
_prog  = st.session_state["checklist_progress"]
_tasks = DEFAULT_CHECKLIST.get(_rs, [])
today  = str(date.today())

def days_until(sop_str):
    try:
        delta = date.fromisoformat(sop_str) - date.today()
        return delta.days
    except Exception:
        return None

def sop_color(days):
    if days is None or days < 0: return "#6b7280"
    if days <= 30:  return "#ef4444"
    if days <= 90:  return "#f59e0b"
    return "#10b981"

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    # Profile card
    st.markdown(f"""
        <div style="background:rgba(37,99,235,0.15);border-radius:10px;padding:12px 14px;
                    margin-bottom:12px;border:1px solid rgba(37,99,235,0.35);">
            <div style="font-weight:700;font-size:1rem;color:#fafafa;">👋 {esc(_nick)}</div>
            <div style="font-size:0.78rem;color:#9ca3af;margin-top:3px;">{_rs} · {_mode.replace('_',' ').title()}</div>
            <div style="font-size:0.82rem;margin-top:5px;">{_avail['emoji']} {_avail['label']}</div>
        </div>
    """, unsafe_allow_html=True)

    # My status
    with st.expander("📍 My Status", expanded=False):
        opts    = [f"{e} {l}" for e,l in AVAILABILITY_OPTIONS]
        cur_idx = next((i for i,(e,l) in enumerate(AVAILABILITY_OPTIONS) if l==_avail.get("label")),0)
        chosen  = st.selectbox("Status", opts, index=cur_idx, label_visibility="collapsed", key="avail_sel")
        note_v  = st.text_input("Note", value=_avail.get("note",""), placeholder="e.g. Arendal office", key="avail_note")
        until_v = st.date_input("Until", value=date.today(), key="avail_until")
        if st.button("✅ Update", use_container_width=True, type="primary", key="upd_avail"):
            idx  = opts.index(chosen)
            em,lb = AVAILABILITY_OPTIONS[idx]
            new_a = {"emoji":em,"label":lb,"note":note_v,"until":str(until_v)}
            st.session_state["availability"] = new_a
            team = st.session_state["team"]
            for m in team:
                if m["name"] == _nick:
                    m.update({"emoji":em,"label":lb,"note":note_v,"until":str(until_v)})
            st.session_state["team"] = team
            st.rerun()

    # Search
    sq = st.text_input("🔍 Search", placeholder="Search codes, links, glossary...",
                       label_visibility="collapsed", key="search")
    if sq and len(sq.strip()) >= 2:
        q = sq.strip().lower()
        res = []
        for term, defn in DEFAULT_GLOSSARY.items():
            if q in term.lower() or q in str(defn).lower():
                res.append(("📖", term, str(defn)[:60]))
        for acro, meaning in DEFAULT_ACRONYMS.items():
            if q in acro.lower() or q in meaning.lower():
                res.append(("🔑", acro, meaning[:60]))
        for c in DEFAULT_WBS:
            if q in c.get("code","").lower() or q in c.get("project","").lower():
                res.append(("⏱️", c["code"], c["project"][:60]))
        for site, buildings in DEFAULT_BUILDING_ACCESS.items():
            for b in buildings:
                if q in b.get("name","").lower() or q in b.get("code","").lower():
                    res.append(("🏢", b["name"], f"Code {b['code']}"))
        for p in DEMO_PROJECTS:
            if q in p["name"].lower():
                res.append(("🚀", p["name"], f"SoP: {p['sop']}"))
        with st.container(border=True):
            if not res:
                st.caption("No results")
            else:
                for icon, title, snippet in res[:6]:
                    st.markdown(f"**{icon} {esc(title)}**")
                    st.caption(esc(snippet))

    st.markdown("---")

    # Navigation
    _mode = st.session_state["user_mode"]
    if _mode == "experienced":
        _pages = [
            "🏠 Home", "👥 Team Availability", "🚀 Projects & SoP",
            "🛠️ My Tools", "🏢 Buildings & Access",
            "📖 Good to Know", "⏱️ Time Reporting", "📚 Onboarding",
        ]
    else:
        _pages = [
            "🏠 Home", "✅ Checklist", "📚 New Joiner Guide",
            "👥 Team Availability", "🚀 Projects & SoP",
            "🛠️ My Tools", "🏢 Buildings & Access",
            "📖 Good to Know", "⏱️ Time Reporting",
        ]
    page = st.radio("Navigation", _pages, label_visibility="collapsed", key="nav")

    st.markdown("---")

    with st.popover("🔗 Quick Links", use_container_width=True):
        ql = DEFAULT_LINKS
        st.caption("**Common**")
        for n, u in ql.get("Common",{}).items():
            st.link_button(f"🔗 {n}", u, use_container_width=True)
        if ql.get(_rs):
            st.caption(f"**{_rs}**")
            for n, u in ql[_rs].items():
                st.link_button(f"🔗 {n}", u, use_container_width=True)

    sw = "⚡ Experienced mode" if _mode=="new_joiner" else "🆕 New Joiner mode"
    if st.button(sw, use_container_width=True):
        st.session_state["user_mode"] = "experienced" if _mode=="new_joiner" else "new_joiner"
        st.rerun()
    if st.button("🔄 Restart demo", use_container_width=True):
        for k in list(st.session_state.keys()): del st.session_state[k]
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: HOME
# ─────────────────────────────────────────────────────────────────────────────
if page == "🏠 Home":
    # Hero
    done  = sum(1 for t in _tasks if _prog.get(t["task"],False))
    total = len(_tasks)
    pct   = int(done/total*100) if total else 0

    st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1e3a5f 0%,#1d4ed8 100%);
                    border-radius:16px;padding:28px 32px;margin-bottom:20px;">
            <div style="font-size:1.7rem;font-weight:800;color:#fff;">🚌 {APP_NAME}</div>
            <div style="color:#bfdbfe;margin-top:4px;font-size:0.9rem;">{APP_FULL}</div>
            <div style="margin-top:14px;display:flex;gap:24px;flex-wrap:wrap;">
                <div style="color:#fff;"><span style="opacity:0.7;font-size:0.8rem;">ROLE</span><br><strong>{_rs}</strong></div>
                <div style="color:#fff;"><span style="opacity:0.7;font-size:0.8rem;">STATUS</span><br><strong>{_avail['emoji']} {_avail['label']}</strong></div>
                <div style="color:#fff;"><span style="opacity:0.7;font-size:0.8rem;">PROGRESS</span><br><strong>{pct}% ({done}/{total} tasks)</strong></div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        # News feed
        st.markdown("### 📰 Latest News")
        for item in DEMO_NEWS[:3]:
            with st.container(border=True):
                c1, c2 = st.columns([5,1])
                c1.markdown(f"**{item['title']}**")
                c2.caption(item["tag"])
                st.caption(f"📅 {item['date']}")
                st.markdown(item["body"])

        # SoP countdown strip
        st.markdown("### 🚀 Upcoming SoP Deadlines")
        upcoming = sorted([p for p in DEMO_PROJECTS if days_until(p["sop"]) is not None and days_until(p["sop"]) >= 0],
                          key=lambda p: days_until(p["sop"]))[:3]
        for p in upcoming:
            d = days_until(p["sop"])
            col = sop_color(d)
            st.markdown(
                f"<div style='display:flex;align-items:center;justify-content:space-between;"
                f"background:#1a1d27;border-radius:8px;padding:10px 14px;margin-bottom:6px;"
                f"border-left:4px solid {col};'>"
                f"<div><div style='font-weight:600;color:#fafafa;'>{esc(p['name'])}</div>"
                f"<div style='font-size:0.78rem;color:#9ca3af;'>{p['phase']} · {p['owner']}</div></div>"
                f"<div style='text-align:right;'>"
                f"<div style='font-size:1.4rem;font-weight:800;color:{col};'>{d}</div>"
                f"<div style='font-size:0.7rem;color:#9ca3af;'>days</div></div></div>",
                unsafe_allow_html=True
            )

    with col2:
        # Team availability snapshot
        st.markdown("### 👥 Team Today")
        team  = st.session_state["team"]
        counts = {}
        for m in team:
            until = m.get("until","")
            lb = m.get("label","Unknown") if not until or until >= today else "Unknown"
            counts[lb] = counts.get(lb,0)+1
        for status in STATUS_ORDER:
            cnt = counts.get(status,0)
            if not cnt: continue
            e = next((em for em,lb in AVAILABILITY_OPTIONS if lb==status),"❓")
            st.markdown(
                f"<div style='display:flex;justify-content:space-between;align-items:center;"
                f"background:{STATUS_COLORS[status]};border-radius:8px;padding:8px 12px;margin-bottom:4px;'>"
                f"<span style='color:#fafafa;'>{e} {esc(status)}</span>"
                f"<span style='font-weight:700;color:#fafafa;'>{cnt}</span></div>",
                unsafe_allow_html=True
            )

        # Team poll
        st.markdown("### 📊 Team Poll")
        poll = DEMO_POLLS[0]
        votes = st.session_state.get("poll_votes",{})
        if "poll_0" in votes:
            st.success(f"✅ You voted: **{votes['poll_0']}**")
            st.caption("Poll results (demo):")
            for opt in poll["opts"]:
                is_mine = opt == votes["poll_0"]
                pct_bar = 40 if is_mine else 15
                st.markdown(
                    f"<div style='margin-bottom:4px;'><div style='font-size:0.8rem;color:#d1d5db;'>{esc(opt)}</div>"
                    f"<div style='height:6px;background:#374151;border-radius:3px;'>"
                    f"<div style='height:6px;width:{pct_bar}%;background:#3b82f6;border-radius:3px;'></div>"
                    f"</div></div>",
                    unsafe_allow_html=True
                )
        else:
            st.caption(poll["q"])
            for opt in poll["opts"]:
                if st.button(opt, key=f"poll_{opt}", use_container_width=True):
                    st.session_state["poll_votes"]["poll_0"] = opt
                    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TEAM AVAILABILITY
# ─────────────────────────────────────────────────────────────────────────────
elif page == "👥 Team Availability":
    st.markdown("## 👥 Team Availability")
    st.caption("Update your own status in the sidebar → 📍 My Status")

    team   = st.session_state["team"]
    groups = {}
    for m in team:
        until = m.get("until","")
        label = m.get("label","Unknown") if not until or until >= today else "Unknown"
        emoji = m.get("emoji","❓") if label != "Unknown" else "❓"
        groups.setdefault(label,[]).append({**m,"emoji":emoji,"label":label})

    for status in STATUS_ORDER:
        members = groups.get(status,[])
        if not members: continue
        e = next((em for em,lb in AVAILABILITY_OPTIONS if lb==status),"❓")
        st.markdown(f"**{e} {status}** — {len(members)} member(s)")
        cols = st.columns(min(len(members),4))
        for i, m in enumerate(members):
            with cols[i%4]:
                r_short = short(m.get("role",""))
                note    = m.get("note","")
                until   = m.get("until","")
                is_me   = m.get("name") == _nick
                bg      = STATUS_COLORS.get(status,"rgba(0,0,0,0.04)")
                border  = "border:2px solid #3b82f6;" if is_me else "border:1px solid #374151;"
                card    = f"<div style='background:{bg};border-radius:10px;padding:12px;margin-bottom:8px;{border}'>"
                card   += f"<div style='font-weight:700;color:#fafafa;'>{esc(m['name'])}{' 🫵' if is_me else ''}</div>"
                card   += f"<div style='font-size:0.78rem;color:#9ca3af;'>{esc(r_short)}</div>"
                if note:  card += f"<div style='font-size:0.78rem;color:#d1d5db;margin-top:4px;'>📝 {esc(note)}</div>"
                if until and until > today: card += f"<div style='font-size:0.72rem;color:#6b7280;'>Until {esc(until)}</div>"
                card += "</div>"
                st.markdown(card, unsafe_allow_html=True)
        st.markdown("")

    st.markdown("---")
    st.markdown("### 📊 Today's Summary")
    counts = {}
    for m in team:
        until = m.get("until","")
        lb = m.get("label","Unknown") if not until or until >= today else "Unknown"
        counts[lb] = counts.get(lb,0)+1
    cols = st.columns(max(len(counts),1))
    for i,(lb,cnt) in enumerate(sorted(counts.items())):
        e = next((em for em,l in AVAILABILITY_OPTIONS if l==lb),"❓")
        with cols[i]:
            with st.container(border=True):
                st.metric(f"{e} {lb}", cnt)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: PROJECTS & SOP
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🚀 Projects & SoP":
    st.markdown("## 🚀 Projects & SoP Countdown")
    st.caption("Time remaining to Start of Production for active projects.")

    for p in DEMO_PROJECTS:
        d    = days_until(p["sop"])
        col  = sop_color(d)
        stat = p["status"]
        stat_color = "#10b981" if stat=="On track" else "#ef4444" if stat=="At risk" else "#6b7280"

        with st.container(border=True):
            c1, c2, c3 = st.columns([5,2,1])
            with c1:
                st.markdown(f"### {p['name']}")
                st.caption(f"Phase: **{p['phase']}** · Owner: **{p['owner']}** · SoP: **{p['sop']}**")
            with c2:
                if d is not None and d >= 0:
                    st.markdown(
                        f"<div style='text-align:center;padding:12px;background:rgba(255,255,255,0.04);border-radius:10px;'>"
                        f"<div style='font-size:2.2rem;font-weight:900;color:{col};'>{d}</div>"
                        f"<div style='font-size:0.75rem;color:#9ca3af;'>days to SoP</div></div>",
                        unsafe_allow_html=True
                    )
                elif d is not None and d < 0:
                    st.markdown(
                        f"<div style='text-align:center;padding:12px;background:rgba(255,255,255,0.04);border-radius:10px;'>"
                        f"<div style='font-size:1.2rem;font-weight:700;color:#6b7280;'>SoP passed</div>"
                        f"<div style='font-size:0.75rem;color:#6b7280;'>{abs(d)} days ago</div></div>",
                        unsafe_allow_html=True
                    )
            with c3:
                st.markdown(
                    f"<div style='margin-top:16px;padding:5px 10px;background:{stat_color}22;"
                    f"border:1px solid {stat_color}44;border-radius:20px;font-size:0.78rem;"
                    f"color:{stat_color};text-align:center;white-space:nowrap;'>{esc(stat)}</div>",
                    unsafe_allow_html=True
                )

    st.markdown("---")
    st.info("💡 In the full version, projects and SoP dates are managed via the Admin panel and stored in MongoDB.")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: MY TOOLS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🛠️ My Tools":
    st.markdown("## 🛠️ My Tools")
    ql = DEFAULT_LINKS
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Common**")
        for n, u in ql.get("Common",{}).items():
            st.link_button(f"🔗 {n}", u, use_container_width=True)
    with c2:
        if ql.get(_rs):
            st.markdown(f"**{_rs} tools**")
            for n, u in ql[_rs].items():
                st.link_button(f"🔗 {n}", u, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: BUILDINGS & ACCESS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🏢 Buildings & Access":
    st.markdown("## 🏢 Buildings & Access")
    for site, buildings in DEFAULT_BUILDING_ACCESS.items():
        with st.expander(f"📍 {site}", expanded=True):
            for b in buildings:
                c1,c2,c3 = st.columns([3,1,3])
                c1.markdown(f"**{b['name']}**")
                c2.markdown(f"`{b['code']}`")
                c3.caption(b.get("note",""))
    st.info("🗺️ Building maps will appear here once uploaded via Admin panel in the full version.")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: GOOD TO KNOW
# ─────────────────────────────────────────────────────────────────────────────
elif page == "📖 Good to Know":
    st.markdown("## 📖 Good to Know")
    tab_g, tab_a = st.tabs(["📖 Glossary","🔑 Acronyms"])
    with tab_g:
        q = st.text_input("🔍 Search glossary", label_visibility="collapsed", placeholder="Search...", key="gq")
        for term, defn in DEFAULT_GLOSSARY.items():
            if not q or q.lower() in term.lower() or q.lower() in str(defn).lower():
                with st.container(border=True):
                    st.markdown(f"**{term}**")
                    st.markdown(defn)
    with tab_a:
        q2 = st.text_input("🔍 Search", label_visibility="collapsed", placeholder="Search...", key="aq")
        cols = st.columns(2)
        for i,(acro,meaning) in enumerate(DEFAULT_ACRONYMS.items()):
            if not q2 or q2.lower() in acro.lower() or q2.lower() in meaning.lower():
                with cols[i%2]:
                    st.markdown(f"**{acro}** — {meaning}")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TIME REPORTING
# ─────────────────────────────────────────────────────────────────────────────
elif page == "⏱️ Time Reporting":
    st.markdown("## ⏱️ Time Reporting — WBS Codes")
    filt = st.selectbox("Show codes for", ["All roles"]+[short(r) for r in ROLES], key="wbs_f")
    q3   = st.text_input("🔍 Search", label_visibility="collapsed", placeholder="Search code or project...", key="wbsq")
    billable    = [c for c in DEFAULT_WBS if c["description"]=="Billable"]
    nonbillable = [c for c in DEFAULT_WBS if c["description"]=="Non-billable"]
    def show_wbs(codes):
        for c in codes:
            if filt != "All roles" and c["category"] not in ("All",filt): continue
            if q3 and q3.lower() not in c["code"].lower() and q3.lower() not in c["project"].lower(): continue
            r1,r2,r3 = st.columns([2,4,1])
            r1.markdown(f"`{c['code']}`")
            r2.markdown(c["project"])
            r3.caption(c["category"])
    t1,t2 = st.tabs(["💰 Billable","📋 Non-billable"])
    with t1: show_wbs(billable)
    with t2: show_wbs(nonbillable)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: NEW JOINER GUIDE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "📚 New Joiner Guide":
    st.markdown("## 📚 New Joiner Guide")
    st.caption(f"Everything you need to know in your first weeks as a **{_rs}**.")

    tab_info, tab_check, tab_notes = st.tabs(["📋 Key Information","✅ Checklist","📖 Team Notes"])

    with tab_info:
        st.markdown("### 🏁 Getting Started")
        for topic, info in DEMO_NEW_JOINER_INFO.items():
            with st.container(border=True):
                st.markdown(f"**{topic}**")
                st.markdown(info)

    with tab_check:
        done  = sum(1 for t in _tasks if _prog.get(t["task"],False))
        total = len(_tasks)
        st.markdown(f"**{done}/{total} tasks completed**")
        if total: st.progress(done/total)
        st.markdown("---")
        for phase in ["Day 1","Week 1","Month 1","Month 2","Month 3"]:
            pt = [t for t in _tasks if t["phase"]==phase]
            if not pt: continue
            ph_done = sum(1 for t in pt if _prog.get(t["task"],False))
            with st.container(border=True):
                st.markdown(f"**🗓️ {phase}** — {ph_done}/{len(pt)}")
                st.progress(ph_done/len(pt))
                for t in pt:
                    checked = _prog.get(t["task"],False)
                    new_val = st.checkbox(t["task"], value=checked, key=f"nj_{t['task'][:40]}")
                    if new_val != checked:
                        _prog[t["task"]] = new_val
                        st.session_state["checklist_progress"] = _prog
                        st.rerun()
                    if t.get("tip"): st.caption(f"💡 {t['tip']}")

    with tab_notes:
        st.info(f"📋 **{_rs} Team Notes** — role-specific guidance and onboarding notes will appear here in the full version.")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: CHECKLIST (experienced mode version)
# ─────────────────────────────────────────────────────────────────────────────
elif page == "✅ Checklist":
    st.markdown(f"## ✅ Onboarding Checklist — {_rs}")
    for phase in ["Day 1","Week 1","Month 1","Month 2","Month 3"]:
        pt = [t for t in _tasks if t["phase"]==phase]
        if not pt: continue
        done = sum(1 for t in pt if _prog.get(t["task"],False))
        with st.container(border=True):
            st.markdown(f"### 🗓️ {phase} — {done}/{len(pt)}")
            st.progress(done/len(pt))
            for t in pt:
                checked = _prog.get(t["task"],False)
                new_val = st.checkbox(t["task"], value=checked, key=f"cl_{t['task'][:40]}")
                if new_val != checked:
                    _prog[t["task"]] = new_val
                    st.session_state["checklist_progress"] = _prog
                    st.rerun()
                if t.get("tip"): st.caption(f"💡 {t['tip']}")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: ONBOARDING (experienced reference)
# ─────────────────────────────────────────────────────────────────────────────
elif page == "📚 Onboarding":
    st.markdown("## 📚 Onboarding Reference")
    st.caption("Onboarding materials for reference — switch to New Joiner mode to track progress interactively.")
    for phase in ["Day 1","Week 1","Month 1","Month 2","Month 3"]:
        pt = [t for t in _tasks if t["phase"]==phase]
        if not pt: continue
        st.markdown(f"**{phase}**")
        for t in pt:
            st.markdown(f"- {t['task']}")
            if t.get("tip"): st.caption(f"  💡 {t['tip']}")
