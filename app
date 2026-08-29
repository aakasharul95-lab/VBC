"""
VB-SPAE Hub — Demo Version
No login, no database. All data in session state.
"""
import streamlit as st
import html
from datetime import date, timedelta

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

def esc(s): return html.escape(str(s))
def short(role): return ROLE_SHORT.get(role, role)

# ── Demo team members (pre-populated so the availability page looks good) ──
DEMO_TEAM = [
    {"name":"Alex",    "role":"Service Engineer (SE)",                "emoji":"🏢","label":"In Office",        "note":"Arendal",      "until": str(date.today())},
    {"name":"Jordan",  "role":"Spare Part Engineer (SPE)",            "emoji":"🏠","label":"Working from Home", "note":"",             "until": str(date.today())},
    {"name":"Morgan",  "role":"Technical Information Engineer (TIE)", "emoji":"🚗","label":"Site Visit",        "note":"Customer GOT", "until": str(date.today())},
    {"name":"Taylor",  "role":"Spare Part Information Engineer (SPIE)","emoji":"📅","label":"Training",         "note":"Navigator",    "until": str(date.today())},
    {"name":"Riley",   "role":"Required Parts Engineer (RPE)",        "emoji":"🏢","label":"In Office",         "note":"",             "until": str(date.today())},
    {"name":"Casey",   "role":"Service Engineer (SE)",                "emoji":"🏖️","label":"Leave",            "note":"Back Monday",  "until": str(date.today() + timedelta(days=3))},
]

DEFAULT_CHECKLIST = {
    "SE":   [
        {"phase":"Day 1",   "task":"Set up laptop and accounts",         "tip":"IT helpdesk or your buddy can help"},
        {"phase":"Day 1",   "task":"Meet your buddy and team",           "tip":"Introduce yourself in Teams"},
        {"phase":"Day 1",   "task":"Get building access card",           "tip":"Contact reception on arrival"},
        {"phase":"Week 1",  "task":"Complete mandatory Navigator training","tip":"Check your Navigator learning plan"},
        {"phase":"Week 1",  "task":"Shadow first service case",          "tip":"Ask your buddy to include you"},
        {"phase":"Week 1",  "task":"Set up WBS time reporting",          "tip":"See Time Reporting tab for codes"},
        {"phase":"Month 1", "task":"Complete SE onboarding modules",     "tip":"In Navigator learning system"},
        {"phase":"Month 1", "task":"First independent case review",      "tip":"Have buddy review your work"},
        {"phase":"Month 3", "task":"Complete SE knowledge quiz",         "tip":"Under Quiz tab"},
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
    {"code":"T10-00001-BUS-01","project":"Bus Service Engineering",     "category":"SE",   "description":"Billable"},
    {"code":"T10-00002-BUS-01","project":"Bus Spare Parts Engineering",  "category":"SPE",  "description":"Billable"},
    {"code":"T10-00003-BUS-01","project":"Technical Information",        "category":"TIE",  "description":"Billable"},
    {"code":"T10-00004-BUS-01","project":"Spare Parts Information",      "category":"SPIE", "description":"Billable"},
    {"code":"T10-00005-BUS-01","project":"Required Parts Engineering",   "category":"RPE",  "description":"Billable"},
    {"code":"T00-INTERNAL-001","project":"Internal meetings",            "category":"All",  "description":"Non-billable"},
    {"code":"T00-TRAINING-001","project":"Training & development",       "category":"All",  "description":"Non-billable"},
    {"code":"T00-ADMIN-0001", "project":"Admin & planning",              "category":"All",  "description":"Non-billable"},
]

DEFAULT_LINKS = {
    "Common": {"Navigator":"https://navigator.volvo.com","ServiceNow":"https://volvo.service-now.com","Teams":"https://teams.microsoft.com","Outlook":"https://outlook.office.com"},
    "SE":     {"GRIPS SE":"https://grips.volvo.com","VST":"https://vst.volvo.com"},
    "SPE":    {"Parts Portal":"https://parts.volvo.com"},
    "TIE":    {"GRIPS TI":"https://grips.volvo.com","Acrolinx":"https://acrolinx.volvo.com"},
    "SPIE":   {"Parts Info System":"https://parts.volvo.com"},
    "RPE":    {"Parts Database":"https://parts.volvo.com"},
}

DEFAULT_GLOSSARY = {
    "PQE":   "Peer Quality Review — review process for service instructions",
    "VST":   "Volvo Standard Time — time estimate for service operations",
    "GRIPS": "Global Repair Information Publishing System — authoring tool for service docs",
    "TR":    "Technical Reference — specification document referenced in service instructions",
    "BOM":   "Bill of Materials — complete list of parts required for a product",
    "SOP":   "Standard Operating Procedure",
    "WFH":   "Working from Home",
}

DEFAULT_ACRONYMS = {
    "SE":"Service Engineer","SPE":"Spare Part Engineer",
    "TIE":"Technical Information Engineer","SPIE":"Spare Part Information Engineer",
    "RPE":"Required Parts Engineer","VB":"Volvo Buses","GOT":"Gothenburg",
    "AMT":"After-Market & Technology","SoP":"Start of Production","EoP":"End of Production",
}

DEFAULT_BUILDING_ACCESS = {
    "Gothenburg — Buses HQ": [
        {"name":"Main Entrance",     "code":"1234","note":"Valid Mon-Fri 07:00-18:00"},
        {"name":"Parking Garage B",  "code":"5678","note":"Valid all hours with access card"},
    ],
    "Gothenburg — Arendal": [
        {"name":"Main Gate ARL",     "code":"2345","note":""},
        {"name":"East entrance ARHK","code":"3456","note":""},
    ],
}

# ── Page config ────────────────────────────────────────────────────────────
st.set_page_config(page_title=APP_NAME, page_icon="🚌", layout="wide")

# ── Session init ───────────────────────────────────────────────────────────
DEFAULTS = {
    "wizard_done": False,
    "user_role":   ROLES[0],
    "user_mode":   "experienced",
    "nickname":    "",
    "availability":{"emoji":"🏢","label":"In Office","note":"","until":str(date.today())},
    "checklist_progress": {},
    "team":        [dict(m) for m in DEMO_TEAM],
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Wizard ─────────────────────────────────────────────────────────────────
if not st.session_state["wizard_done"]:
    st.markdown(f"""
        <div style="max-width:600px;margin:60px auto 0;text-align:center;">
            <div style="font-size:3.5rem;">🚌</div>
            <h1 style="font-size:2rem;font-weight:800;margin:8px 0 4px;">{APP_NAME}</h1>
            <p style="opacity:0.6;margin-bottom:24px;">{APP_FULL}</p>
            <div style="background:#fff3cd;border-radius:10px;padding:10px 16px;font-size:0.85rem;margin-bottom:24px;">
                🚧 <strong>Demo mode</strong> — no login or database needed
            </div>
        </div>
    """, unsafe_allow_html=True)
    col = st.columns([1,2,1])[1]
    with col:
        with st.container(border=True):
            nickname = st.text_input("Your name / nickname", placeholder="e.g. Alex")
            role     = st.selectbox("Your role", ROLES)
            mode     = st.radio("I am a...", ["🆕 New joiner","⚡ Experienced"], index=1, label_visibility="collapsed")
            if st.button("🚀 Enter app", use_container_width=True, type="primary"):
                rs = short(role)
                me = {"name":nickname.strip() or "Me","role":role,
                      "emoji":"🏢","label":"In Office","note":"","until":str(date.today())}
                team = [m for m in st.session_state["team"] if m.get("name") != (nickname.strip() or "Me")]
                team.insert(0, me)
                st.session_state.update({
                    "wizard_done":True,"user_role":role,"nickname":nickname.strip(),
                    "user_mode":"experienced" if mode.startswith("⚡") else "new_joiner",
                    "availability":{"emoji":"🏢","label":"In Office","note":"","until":str(date.today())},
                    "team": team,
                })
                st.rerun()
    st.stop()

# ── Helpers ────────────────────────────────────────────────────────────────
_role   = st.session_state["user_role"]
_rs     = short(_role)
_mode   = st.session_state["user_mode"]
_nick   = st.session_state["nickname"] or _rs
_avail  = st.session_state["availability"]
_prog   = st.session_state["checklist_progress"]
_tasks  = DEFAULT_CHECKLIST.get(_rs,[])

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
        <div style="background:rgba(37,99,235,0.08);border-radius:10px;padding:12px 14px;margin-bottom:12px;border:1px solid rgba(37,99,235,0.2);">
            <div style="font-weight:700;font-size:1rem;">👋 {esc(_nick)}</div>
            <div style="font-size:0.78rem;opacity:0.6;margin-top:3px;">{_rs} · {_mode.replace('_',' ').title()}</div>
            <div style="font-size:0.78rem;margin-top:4px;">{_avail['emoji']} {_avail['label']}</div>
        </div>
    """, unsafe_allow_html=True)

    # Status quick set
    with st.expander(f"📍 My Status", expanded=False):
        opts = [f"{e} {l}" for e,l in AVAILABILITY_OPTIONS]
        cur_idx = next((i for i,(e,l) in enumerate(AVAILABILITY_OPTIONS) if l==_avail.get("label")), 0)
        chosen  = st.selectbox("Status", opts, index=cur_idx, label_visibility="collapsed", key="avail_sel")
        note_v  = st.text_input("Note", value=_avail.get("note",""), placeholder="e.g. Arendal office", key="avail_note")
        until_v = st.date_input("Until", value=date.today(), key="avail_until")
        if st.button("✅ Update", use_container_width=True, type="primary", key="upd_avail"):
            idx      = opts.index(chosen)
            em, lb   = AVAILABILITY_OPTIONS[idx]
            new_a    = {"emoji":em,"label":lb,"note":note_v,"until":str(until_v)}
            st.session_state["availability"] = new_a
            # Update in demo team
            team = st.session_state["team"]
            for m in team:
                if m["name"] == _nick:
                    m.update({"emoji":em,"label":lb,"note":note_v,"until":str(until_v)})
            st.session_state["team"] = team
            st.rerun()

    # Search
    sq = st.text_input("🔍 Search", placeholder="Search codes, links, glossary...",
                       key="search", label_visibility="collapsed")
    if sq and len(sq.strip()) >= 2:
        q = sq.strip().lower()
        res = []
        for term, defn in DEFAULT_GLOSSARY.items():
            if q in term.lower() or q in str(defn).lower():
                res.append(("📖",term,str(defn)[:60],"📖 Good to Know"))
        for acro, meaning in DEFAULT_ACRONYMS.items():
            if q in acro.lower() or q in meaning.lower():
                res.append(("🔑",acro,meaning[:60],"📖 Good to Know"))
        for c in DEFAULT_WBS:
            if q in c.get("code","").lower() or q in c.get("project","").lower():
                res.append(("⏱️",c["code"],c["project"][:60],"⏱️ Time Reporting"))
        for site, buildings in DEFAULT_BUILDING_ACCESS.items():
            for b in buildings:
                if q in b.get("name","").lower() or q in b.get("code","").lower():
                    res.append(("🏢",b["name"],f"Code {b['code']}","🏢 Buildings"))
        with st.container(border=True):
            if not res:
                st.caption("No results")
            else:
                for icon,title,snippet,page_hint in res[:6]:
                    st.markdown(f"**{icon} {esc(title)}**")
                    st.caption(f"{esc(snippet)} · {esc(page_hint)}")

    st.markdown("---")

    _mode = st.session_state["user_mode"]
    if _mode == "experienced":
        _pages = ["🛠️ My Tools","👥 Team Availability","🏢 Buildings & Access",
                  "📖 Good to Know","⏱️ Time Reporting","📚 Onboarding"]
    else:
        _pages = ["🏠 Dashboard","✅ Checklist","📚 Requests & Learning",
                  "👥 Team Availability","🏢 Buildings & Access",
                  "📖 Good to Know","⏱️ Time Reporting"]
    page = st.radio("Navigation", _pages, label_visibility="collapsed", key="nav")

    st.markdown("---")
    with st.popover("🔗 Quick Links", use_container_width=True):
        ql = DEFAULT_LINKS
        if ql.get("Common"):
            st.caption("**Common**")
            for n,u in ql["Common"].items():
                st.link_button(f"🔗 {n}", u, use_container_width=True)
        if ql.get(_rs):
            st.caption(f"**{_rs}**")
            for n,u in ql[_rs].items():
                st.link_button(f"🔗 {n}", u, use_container_width=True)

    sw = "⚡ Switch to Experienced" if _mode=="new_joiner" else "🆕 Switch to New Joiner"
    if st.button(sw, use_container_width=True):
        st.session_state["user_mode"] = "experienced" if _mode=="new_joiner" else "new_joiner"
        st.rerun()

    if st.button("🔄 Restart demo", use_container_width=True):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()

# ── MY TOOLS ──────────────────────────────────────────────────────────────
if page == "🛠️ My Tools":
    st.markdown("## 🛠️ My Tools")
    ql = DEFAULT_LINKS
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Common**")
        for n,u in ql.get("Common",{}).items():
            st.link_button(f"🔗 {n}", u, use_container_width=True)
    with c2:
        if ql.get(_rs):
            st.markdown(f"**{_rs} tools**")
            for n,u in ql[_rs].items():
                st.link_button(f"🔗 {n}", u, use_container_width=True)

# ── TEAM AVAILABILITY ──────────────────────────────────────────────────────
elif page == "👥 Team Availability":
    st.markdown("## 👥 Team Availability")
    st.caption("Live status for all team members. Update your own status in the sidebar.")

    team = st.session_state["team"]
    today = str(date.today())

    STATUS_COLORS = {
        "In Office":         "rgba(16,185,129,0.10)",
        "Working from Home": "rgba(59,130,246,0.10)",
        "Site Visit":        "rgba(245,158,11,0.10)",
        "Training":          "rgba(139,92,246,0.10)",
        "Leave":             "rgba(236,72,153,0.10)",
        "Sick":              "rgba(239,68,68,0.10)",
        "Unknown":           "rgba(100,116,139,0.08)",
    }

    # Group by status
    groups = {}
    for m in team:
        until = m.get("until","")
        if until and until < today:
            label = "Unknown"
            emoji = "❓"
        else:
            label = m.get("label","Unknown")
            emoji = m.get("emoji","❓")
        groups.setdefault(label,[]).append({**m,"emoji":emoji,"label":label})

    STATUS_ORDER = ["In Office","Working from Home","Site Visit","Training","Leave","Sick","Unknown"]
    for status in STATUS_ORDER:
        members = groups.get(status,[])
        if not members:
            continue
        e = next((em for em,lb in AVAILABILITY_OPTIONS if lb==status),"❓")
        st.markdown(f"**{e} {status}** — {len(members)} member(s)")
        cols = st.columns(min(len(members),4))
        for i, m in enumerate(members):
            with cols[i%4]:
                r_short = short(m.get("role",""))
                note    = m.get("note","")
                until   = m.get("until","")
                is_me   = m.get("name") == _nick
                bg    = STATUS_COLORS.get(status, "rgba(0,0,0,0.04)")
                border = "border:2px solid #2563eb;" if is_me else ""
                card  = f"<div style='background:{bg};border-radius:10px;padding:12px;margin-bottom:8px;{border}'>"
                card += f"<div style='font-weight:700;'>{esc(m['name'])}{"  🫵" if is_me else ""}</div>"
                card += f"<div style='font-size:0.78rem;opacity:0.6;'>{esc(r_short)}</div>"
                if note:  card += f"<div style='font-size:0.78rem;margin-top:4px;'>📝 {esc(note)}</div>"
                if until and until > today: card += f"<div style='font-size:0.72rem;opacity:0.5;'>Until {esc(until)}</div>"
                card += "</div>"
                st.markdown(card, unsafe_allow_html=True)
        st.markdown("")

    # Summary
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

# ── BUILDINGS & ACCESS ─────────────────────────────────────────────────────
elif page == "🏢 Buildings & Access":
    st.markdown("## 🏢 Buildings & Access")
    for site, buildings in DEFAULT_BUILDING_ACCESS.items():
        with st.expander(f"📍 {site}", expanded=True):
            for b in buildings:
                c1,c2,c3 = st.columns([3,1,3])
                c1.markdown(f"**{b['name']}**")
                c2.markdown(f"`{b['code']}`")
                c3.caption(b.get("note",""))
    st.info("🗺️ Building maps will be uploaded here via Admin panel in the full version.")

# ── GOOD TO KNOW ───────────────────────────────────────────────────────────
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

# ── TIME REPORTING ─────────────────────────────────────────────────────────
elif page == "⏱️ Time Reporting":
    st.markdown("## ⏱️ Time Reporting — WBS Codes")
    filt = st.selectbox("Show codes for", ["All roles"]+[short(r) for r in ROLES], key="wbs_f")
    q3   = st.text_input("🔍 Search", label_visibility="collapsed", placeholder="Search code or project...", key="wbsq")
    billable    = [c for c in DEFAULT_WBS if c["description"] == "Billable"]
    nonbillable = [c for c in DEFAULT_WBS if c["description"] == "Non-billable"]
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

# ── DASHBOARD (new joiner) ─────────────────────────────────────────────────
elif page == "🏠 Dashboard":
    done  = sum(1 for t in _tasks if _prog.get(t["task"],False))
    total = len(_tasks)
    st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1e3a5f,#2563eb);border-radius:16px;padding:32px;color:white;margin-bottom:24px;">
            <div style="font-size:1.8rem;font-weight:800;">Welcome to {APP_NAME} 🚌</div>
            <div style="opacity:0.8;margin-top:6px;">{APP_FULL}</div>
            <div style="margin-top:10px;opacity:0.7;">Role: <strong>{_rs}</strong></div>
        </div>
    """, unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1:
        with st.container(border=True): st.metric("Tasks completed", f"{done}/{total}")
    with c2:
        with st.container(border=True): st.metric("Progress", f"{int(done/total*100) if total else 0}%")
    with c3:
        with st.container(border=True): st.metric("My status", f"{_avail['emoji']} {_avail['label']}")
    if total: st.progress(done/total)
    st.markdown("---")
    st.markdown("### 📋 Next up")
    remaining = [t for t in _tasks if not _prog.get(t["task"],False)]
    for t in remaining[:3]:
        with st.container(border=True):
            c1,c2 = st.columns([5,1])
            c1.markdown(f"**{t['task']}** — *{t['phase']}*")
            if t.get("tip"): c1.caption(t["tip"])
            if c2.button("✅", key=f"dash_{t['task'][:20]}"):
                _prog[t["task"]] = True
                st.session_state["checklist_progress"] = _prog
                st.rerun()

# ── CHECKLIST ─────────────────────────────────────────────────────────────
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

# ── REQUESTS & LEARNING ────────────────────────────────────────────────────
elif page == "📚 Requests & Learning":
    st.markdown("## 📚 Requests & Learning")
    st.info(f"📋 **{_rs} Team Notes** — content will be added here by your team admin. This is where role-specific guidance, key links, and onboarding notes go.")

# ── ONBOARDING REFERENCE ───────────────────────────────────────────────────
elif page == "📚 Onboarding":
    st.markdown("## 📚 Onboarding Reference")
    st.markdown(f"### Checklist for {_rs}")
    for phase in ["Day 1","Week 1","Month 1","Month 2","Month 3"]:
        pt = [t for t in _tasks if t["phase"]==phase]
        if not pt: continue
        st.markdown(f"**{phase}**")
        for t in pt:
            st.markdown(f"- {t['task']}")
            if t.get("tip"): st.caption(f"  💡 {t['tip']}")
