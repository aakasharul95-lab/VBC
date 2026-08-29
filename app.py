"""
VB-SPAE Hub — Advanced Demo
Volvo Buses Service & Parts Assortment Engineering
Sophisticated dark-mode internal tool.
No login/database — all data in session state.
"""
import streamlit as st
import html
from datetime import date, timedelta, datetime
import random

APP_NAME = "VB-SPAE Hub"
APP_FULL = "Volvo Buses — Service & Parts Assortment Engineering"
APP_VERSION = "2.0-demo"

ROLES = [
    "Service Engineer (SE)",
    "Spare Part Engineer (SPE)",
    "Technical Information Engineer (TIE)",
    "Spare Part Information Engineer (SPIE)",
    "Required Parts Engineer (RPE)",
]
ROLE_SHORT = {r: r.split("(")[-1].rstrip(")").strip() for r in ROLES}
ROLE_COLOR = {"SE":"#3b82f6","SPE":"#10b981","TIE":"#a855f7","SPIE":"#f59e0b","RPE":"#ef4444"}

AVAIL_OPTS = [
    ("🏢","In Office"),("🏠","WFH"),("🚗","Site Visit"),
    ("📅","Training"),("🏖️","Leave"),("🤒","Sick"),("❓","Unknown"),
]
AVAIL_COLOR = {
    "In Office":"#10b981","WFH":"#3b82f6","Site Visit":"#f59e0b",
    "Training":"#a855f7","Leave":"#ec4899","Sick":"#ef4444","Unknown":"#6b7280",
}

def esc(s): return html.escape(str(s))
def rs(role): return ROLE_SHORT.get(role, role)
def days_until(d):
    try: return (date.fromisoformat(str(d)) - date.today()).days
    except: return None
def role_col(role): return ROLE_COLOR.get(rs(role),"#6b7280")

TODAY = str(date.today())

# ─────────────────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────────────────
DEMO_TEAM = [
    {"name":"Alex",    "role":"Service Engineer (SE)",                 "emoji":"🏢","label":"In Office",  "note":"ARHK5, desk 4A",      "until":TODAY,"skills":["GRIPS","VST","FH Service","Buses Electric"],"training":85,"exp":4},
    {"name":"Jordan",  "role":"Spare Part Engineer (SPE)",             "emoji":"🏠","label":"WFH",         "note":"Back Thu",             "until":TODAY,"skills":["Parts Portal","BOM Analysis","Supersessions"],"training":92,"exp":7},
    {"name":"Morgan",  "role":"Technical Information Engineer (TIE)",  "emoji":"🚗","label":"Site Visit",  "note":"Customer — Gothenburg", "until":str(date.today()+timedelta(days=1)),"skills":["GRIPS","Acrolinx","PQE","Service Manuals"],"training":78,"exp":3},
    {"name":"Taylor",  "role":"Spare Part Information Engineer (SPIE)","emoji":"📅","label":"Training",    "note":"Navigator — PQE module", "until":TODAY,"skills":["Parts Info","Catalogue","SPIE Workflow"],"training":65,"exp":1},
    {"name":"Riley",   "role":"Required Parts Engineer (RPE)",         "emoji":"🏢","label":"In Office",  "note":"",                      "until":TODAY,"skills":["Parts Validation","BOM","EoP Planning"],"training":88,"exp":5},
    {"name":"Casey",   "role":"Service Engineer (SE)",                 "emoji":"🏖️","label":"Leave",      "note":"Back Monday",            "until":str(date.today()+timedelta(days=3)),"skills":["VST","Service Methods","Warranty"],"training":95,"exp":9},
    {"name":"Sam",     "role":"Technical Information Engineer (TIE)",  "emoji":"🏢","label":"In Office",  "note":"",                      "until":TODAY,"skills":["GRIPS","PQE","Acrolinx","Bus-specific docs"],"training":71,"exp":2},
    {"name":"Dana",    "role":"Spare Part Engineer (SPE)",             "emoji":"🏠","label":"WFH",         "note":"Sprint review @ 14:00", "until":TODAY,"skills":["Parts Portal","Pricing","Supplier Relations"],"training":83,"exp":6},
]

PROJECTS = [
    {"name":"Bus X100 — Next Gen City Bus",   "sop":str(date.today()+timedelta(days=127)),"eop":str(date.today()+timedelta(days=1460)),"phase":"Development","owner":"SE + SPE","status":"On track",    "health":82,"priority":"High",  "bus_type":"City Bus",      "milestones":[{"name":"Design Freeze","date":str(date.today()+timedelta(days=30)),"done":False},{"name":"Parts BOM Complete","date":str(date.today()+timedelta(days=60)),"done":False},{"name":"TI Review","date":str(date.today()+timedelta(days=90)),"done":False},{"name":"SoP","date":str(date.today()+timedelta(days=127)),"done":False}]},
    {"name":"Bus E200 — Electric Articulated","sop":str(date.today()+timedelta(days=43)), "eop":str(date.today()+timedelta(days=1095)),"phase":"Validation", "owner":"All teams","status":"At risk",    "health":54,"priority":"Critical","bus_type":"Electric",     "milestones":[{"name":"Validation Gate","date":str(date.today()+timedelta(days=14)),"done":False},{"name":"Parts Approval","date":str(date.today()+timedelta(days=28)),"done":False},{"name":"SoP","date":str(date.today()+timedelta(days=43)),"done":False}]},
    {"name":"Bus M50 — Midibus Refresh",      "sop":str(date.today()+timedelta(days=312)),"eop":str(date.today()+timedelta(days=2190)),"phase":"Concept",    "owner":"TIE + RPE","status":"On track","health":91,"priority":"Medium","bus_type":"Midibus",       "milestones":[{"name":"Concept Approval","date":str(date.today()+timedelta(days=60)),"done":False},{"name":"Design Start","date":str(date.today()+timedelta(days=120)),"done":False},{"name":"SoP","date":str(date.today()+timedelta(days=312)),"done":False}]},
    {"name":"Legacy B12 — EoP Preparation",  "sop":str(date.today()-timedelta(days=14)), "eop":str(date.today()+timedelta(days=180)), "phase":"EoP",        "owner":"RPE + SPIE","status":"Complete", "health":100,"priority":"Low",  "bus_type":"Legacy",        "milestones":[{"name":"Last Buy","date":str(date.today()-timedelta(days=30)),"done":True},{"name":"EoP Gate","date":str(date.today()-timedelta(days=14)),"done":True}]},
    {"name":"Bus H90 — Hydrogen Coach",       "sop":str(date.today()+timedelta(days=548)),"eop":str(date.today()+timedelta(days=2920)),"phase":"Concept",    "owner":"SE + TIE","status":"On track",  "health":78,"priority":"High",  "bus_type":"Hydrogen Coach","milestones":[{"name":"Feasibility","date":str(date.today()+timedelta(days=90)),"done":False},{"name":"SoP","date":str(date.today()+timedelta(days=548)),"done":False}]},
]

NEWS = [
    {"date":TODAY,                              "title":"🚀 VB-SPAE Hub v2.0 launched","body":"Major update with dark mode, KPI dashboard, project tracking, skills matrix and training tracker. Share feedback with the team lead.","tag":"Platform","pin":True},
    {"date":str(date.today()-timedelta(days=1)),"title":"⚠️ E200 SoP at risk — action needed","body":"The E200 Electric Articulated project is at risk due to delayed parts validation. All SPE team members to prioritise BOM sign-off this week.","tag":"Urgent","pin":True},
    {"date":str(date.today()-timedelta(days=3)),"title":"📋 New PQE checklist v4.2 released","body":"Updated PQE checklist now includes electric bus-specific criteria. TIE team to apply from next sprint.","tag":"Quality"},
    {"date":str(date.today()-timedelta(days=5)),"title":"🎓 Navigator training window open","body":"Q2 mandatory training window is now open. Complete all assigned modules by end of month.","tag":"Training"},
    {"date":str(date.today()-timedelta(days=8)),"title":"🔧 Parts portal maintenance — Sat 02:00-06:00","body":"Planned maintenance window for the parts portal. Plan accordingly for weekend work.","tag":"IT"},
    {"date":str(date.today()-timedelta(days=12)),"title":"📊 Q1 department review — highlights","body":"Q1 PQE pass rate reached 94%, up from 89% in Q4. SoP adherence at 87%. Full report available from team lead.","tag":"Metrics"},
]

KPI_DATA = {
    "pqe_pass_rate":      {"value":94, "target":90, "unit":"%",  "trend":+5,  "label":"PQE Pass Rate",        "icon":"✅"},
    "sop_adherence":      {"value":87, "target":85, "unit":"%",  "trend":-2,  "label":"SoP Adherence",         "icon":"🚀"},
    "parts_bom_complete": {"value":78, "target":80, "unit":"%",  "trend":+12, "label":"Parts BOM Complete",    "icon":"🔩"},
    "open_service_cases": {"value":23, "target":20, "unit":"",   "trend":-4,  "label":"Open Service Cases",    "icon":"📋"},
    "training_complete":  {"value":82, "target":85, "unit":"%",  "trend":+8,  "label":"Training Completion",   "icon":"🎓"},
    "avg_vst_accuracy":   {"value":96, "target":95, "unit":"%",  "trend":+1,  "label":"VST Accuracy",          "icon":"⏱️"},
}

ENGINEERING_TOOLS = [
    {"name":"GRIPS","desc":"Global Repair Information Publishing System — authoring tool for service docs","url":"https://grips.volvo.com","roles":["SE","TIE"],"status":"Online","type":"Core"},
    {"name":"VST (Standard Times)","desc":"Volvo Standard Time database — time estimates for all service operations","url":"https://vst.volvo.com","roles":["SE"],"status":"Online","type":"Core"},
    {"name":"Parts Portal","desc":"Spare parts search, pricing and availability","url":"https://parts.volvo.com","roles":["SPE","SPIE","RPE"],"status":"Online","type":"Core"},
    {"name":"Acrolinx","desc":"Language quality tool — checks content against Volvo writing standards","url":"https://acrolinx.volvo.com","roles":["TIE"],"status":"Online","type":"Quality"},
    {"name":"Navigator","desc":"Learning management system — mandatory training and certifications","url":"https://navigator.volvo.com","roles":["All"],"status":"Online","type":"Training"},
    {"name":"ServiceNow","desc":"IT service management — raise requests, access, incidents","url":"https://volvo.service-now.com","roles":["All"],"status":"Online","type":"Support"},
    {"name":"PLM/Teamcenter","desc":"Product lifecycle management — engineering change management","url":"https://teamcenter.volvo.com","roles":["SE","RPE","TIE"],"status":"Maintenance","type":"Engineering"},
    {"name":"BOM Portal","desc":"Bill of materials management and validation","url":"https://bom.volvo.com","roles":["SPE","RPE","SPIE"],"status":"Online","type":"Engineering"},
    {"name":"Warranty Portal","desc":"Warranty claims analysis and service data","url":"https://warranty.volvo.com","roles":["SE","SPE"],"status":"Online","type":"Core"},
    {"name":"Outlook / Teams","desc":"Email and collaboration platform","url":"https://outlook.office.com","roles":["All"],"status":"Online","type":"Communication"},
]

TRAINING_CATALOG = [
    {"name":"PQE Peer Quality Review Fundamentals",  "mandatory":True, "roles":["TIE","SE"],          "duration":"4h",  "expires_months":12},
    {"name":"Volvo Buses Platform Introduction",     "mandatory":True, "roles":["All"],               "duration":"8h",  "expires_months":None},
    {"name":"GRIPS Authoring Certification",         "mandatory":True, "roles":["TIE"],               "duration":"16h", "expires_months":24},
    {"name":"Safety & Workplace Induction",          "mandatory":True, "roles":["All"],               "duration":"2h",  "expires_months":12},
    {"name":"Parts BOM Validation Workflow",         "mandatory":True, "roles":["SPE","RPE","SPIE"],  "duration":"6h",  "expires_months":None},
    {"name":"Electric Bus Technical Overview",       "mandatory":True, "roles":["All"],               "duration":"4h",  "expires_months":None},
    {"name":"Acrolinx Language Quality Tool",        "mandatory":False,"roles":["TIE"],               "duration":"2h",  "expires_months":None},
    {"name":"VST Standard Times Methodology",        "mandatory":True, "roles":["SE"],                "duration":"8h",  "expires_months":None},
    {"name":"Supplier Communication & Relations",    "mandatory":False,"roles":["SPE","SPIE"],        "duration":"4h",  "expires_months":None},
    {"name":"FMEA Fundamentals",                     "mandatory":False,"roles":["SE","RPE","TIE"],    "duration":"6h",  "expires_months":None},
    {"name":"Data Security & GDPR",                  "mandatory":True, "roles":["All"],               "duration":"1h",  "expires_months":12},
    {"name":"Fire Safety & Evacuation",              "mandatory":True, "roles":["All"],               "duration":"0.5h","expires_months":12},
]

KNOWLEDGE_BASE = {
    "SE": [
        {"q":"What is the VST tolerance for bus chassis work?","a":"VST has a ±10% tolerance. If actual time deviates >10%, raise a VST review request in ServiceNow. Document reason and submit within 48h of job completion."},
        {"q":"How do I handle a missing part number in a service instruction?","a":"If a part number is missing in GRIPS, tag the step with [PART NUMBER TBD] and raise a parts query to the SPE team via the shared mailbox. Do not publish without resolution."},
        {"q":"Electric bus high-voltage safety procedure","a":"1) Isolate HV system before any work. 2) Lock-out/tag-out per standard 40129831. 3) Verify isolation with approved HV meter. 4) Minimum 2 persons present. 5) Document in workshop log."},
    ],
    "SPE": [
        {"q":"What triggers a parts supersession review?","a":"Supersession reviews are triggered by: (1) Engineering Change Order (ECO), (2) supplier change, (3) 12-month no-sale report, or (4) quality claim. Initiate via Parts Portal → Supersession Workflow."},
        {"q":"How is last-buy quantity calculated for EoP?","a":"Last-buy formula: (avg 24-month demand × remaining warranty years × 1.2 safety factor) + active fleet × failure rate. Submit to RPE team for final approval."},
    ],
    "TIE": [
        {"q":"PQE checklist — which version to use?","a":"Always use the latest PQE checklist from the TIE SharePoint library. As of this update, the current version is v4.2. The version is displayed in the footer of the checklist document."},
        {"q":"Acrolinx failing on valid Volvo terminology?","a":"Add the term to the Volvo custom dictionary via Acrolinx Admin (TIE lead required). Submit the term with usage example and context. Approval takes 2-3 business days."},
    ],
    "SPIE": [
        {"q":"Parts catalogue update cycle","a":"Spare parts catalogues are updated quarterly (Jan, Apr, Jul, Oct). Urgent updates can be expedited — raise via ServiceNow with 'Urgent SPIE' tag. Emergency publish SLA is 48h."},
    ],
    "RPE": [
        {"q":"What is the required parts validation checklist?","a":"Required parts validation covers: (1) Part existence in BOM, (2) correct reference designation, (3) quantity per unit verified, (4) interchangeability confirmed, (5) sourcing strategy aligned with SPE."},
        {"q":"EoP parts escalation path","a":"If a required part is at EoP: (1) Check supersession in Parts Portal. (2) If no supersession exists, escalate to SPE. (3) If no replacement available, raise FMEA impact assessment with SE team."},
    ],
    "All": [
        {"q":"How do I raise a change request?","a":"All engineering changes start with an ECR (Engineering Change Request) in PLM/Teamcenter. Fill in: description, affected systems, impacted documents, requestor, and preliminary impact assessment. Assign to relevant team lead."},
        {"q":"IT access request process","a":"Raise via ServiceNow → Access Management → New Request. Standard access: 1-2 days. Elevated/system access: up to 5 days. Include business justification and manager approval."},
        {"q":"WBS code not in the system?","a":"New WBS codes are approved quarterly by Finance. For urgent project codes, contact your team lead who can submit an expedited request. Use the closest existing code with a note in your time report while waiting."},
    ],
}

MEETINGS = [
    {"title":"E200 SoP Risk Review",        "time":"09:00","day":0, "type":"⚠️ Urgent","attendees":["SE","SPE","RPE"]},
    {"title":"Weekly TIE Sync",             "time":"10:30","day":0, "type":"📅 Regular","attendees":["TIE"]},
    {"title":"Parts BOM Validation — X100", "time":"14:00","day":0, "type":"🔩 Engineering","attendees":["SPE","RPE","SPIE"]},
    {"title":"Department All-Hands",        "time":"09:00","day":2, "type":"👥 All-team","attendees":["All"]},
    {"title":"PQE Review Session",          "time":"13:00","day":2, "type":"✅ Quality","attendees":["TIE","SE"]},
    {"title":"H90 Concept Gate Prep",       "time":"15:00","day":3, "type":"🚀 Project","attendees":["SE","TIE"]},
    {"title":"Q2 Planning",                 "time":"09:00","day":4, "type":"📊 Strategy","attendees":["All"]},
]

ONCALL = [
    {"week":"This week",  "name":"Riley","role":"Required Parts Engineer (RPE)","phone":"+46 70 xxx xxxx"},
    {"week":"Next week",  "name":"Alex", "role":"Service Engineer (SE)",        "phone":"+46 70 xxx xxxx"},
    {"week":"Week after", "name":"Jordan","role":"Spare Part Engineer (SPE)",   "phone":"+46 70 xxx xxxx"},
]

DEFAULT_CHECKLIST = {
    "SE":   [
        {"phase":"Day 1","task":"Set up laptop, email and VPN","tip":"IT helpdesk ext. 1234 or ServiceNow"},
        {"phase":"Day 1","task":"Meet your buddy and immediate team","tip":"Introduce yourself in Teams department channel"},
        {"phase":"Day 1","task":"Get building access card and HV safety briefing","tip":"Reception ARHK5 — mandatory before any workshop access"},
        {"phase":"Week 1","task":"Complete mandatory safety & induction training","tip":"In Navigator — takes ~2h"},
        {"phase":"Week 1","task":"Get GRIPS, VST and Warranty Portal access","tip":"Raise single access request in ServiceNow"},
        {"phase":"Week 1","task":"Shadow first service case with buddy","tip":"Ask buddy to CC you on next case"},
        {"phase":"Week 1","task":"Attend weekly team sync","tip":"Every Monday 09:00 — Teams link in Outlook calendar"},
        {"phase":"Month 1","task":"Complete SE Navigator onboarding path","tip":"~20h total across first month"},
        {"phase":"Month 1","task":"Complete VST Standard Times mandatory training","tip":"In Navigator — required before independent VST work"},
        {"phase":"Month 1","task":"First independent case review with buddy","tip":"Buddy reviews and signs off your first 3 cases"},
        {"phase":"Month 1","task":"Set up WBS time reporting","tip":"See Time & WBS tab for codes"},
        {"phase":"Month 3","task":"Complete Electric Bus Technical Overview","tip":"Mandatory for all SE — in Navigator"},
        {"phase":"Month 3","task":"Complete PQE Peer Quality Review training","tip":"Required to participate in peer reviews"},
        {"phase":"Month 3","task":"First unsupported case closed independently","tip":"Milestone — log in your personal development plan"},
    ],
    "SPE":  [
        {"phase":"Day 1","task":"Set up laptop, email and VPN","tip":"IT helpdesk ext. 1234"},
        {"phase":"Day 1","task":"Meet your buddy and team","tip":"Introduce yourself in Teams"},
        {"phase":"Week 1","task":"Get Parts Portal and BOM Portal access","tip":"ServiceNow access request"},
        {"phase":"Week 1","task":"Complete safety & induction training","tip":"In Navigator"},
        {"phase":"Month 1","task":"Complete Parts BOM Validation Workflow training","tip":"In Navigator — mandatory"},
        {"phase":"Month 1","task":"Complete SPE onboarding Navigator path","tip":"~15h total"},
        {"phase":"Month 1","task":"First BOM validation sign-off with buddy","tip":"Buddy co-signs your first 5 validations"},
        {"phase":"Month 3","task":"Complete Electric Bus Technical Overview","tip":"Mandatory for all roles"},
        {"phase":"Month 3","task":"Independent parts supersession review","tip":"Milestone — buddy to confirm quality"},
    ],
    "TIE":  [
        {"phase":"Day 1","task":"Set up laptop, email and VPN","tip":"IT helpdesk"},
        {"phase":"Day 1","task":"Get GRIPS authoring access","tip":"TIE lead approves — ServiceNow request"},
        {"phase":"Week 1","task":"Complete GRIPS Authoring Certification","tip":"16h course in Navigator — priority task"},
        {"phase":"Week 1","task":"Complete safety & induction training","tip":"In Navigator"},
        {"phase":"Week 1","task":"Shadow PQE review with buddy","tip":"Ask buddy to include you in next review"},
        {"phase":"Month 1","task":"Complete TIE Navigator onboarding path","tip":"~20h total"},
        {"phase":"Month 1","task":"Get Acrolinx access and complete training","tip":"ServiceNow access + 2h Navigator module"},
        {"phase":"Month 1","task":"First PQE review co-authored with buddy","tip":"TIE lead co-signs your first 5 reviews"},
        {"phase":"Month 3","task":"Independent PQE review milestone","tip":"First solo PQE — submit to TIE lead for approval"},
    ],
    "SPIE": [
        {"phase":"Day 1","task":"Set up laptop, email and VPN","tip":"IT helpdesk"},
        {"phase":"Day 1","task":"Meet your buddy and team","tip":"Introduce yourself in Teams"},
        {"phase":"Week 1","task":"Get Parts Info System access","tip":"ServiceNow access request"},
        {"phase":"Week 1","task":"Complete safety & induction training","tip":"In Navigator"},
        {"phase":"Month 1","task":"Complete SPIE Navigator onboarding path","tip":"~12h total"},
        {"phase":"Month 1","task":"First catalogue update with buddy","tip":"Buddy co-approves first 3 updates"},
        {"phase":"Month 3","task":"Complete Electric Bus Technical Overview","tip":"Mandatory for all roles"},
    ],
    "RPE":  [
        {"phase":"Day 1","task":"Set up laptop, email and VPN","tip":"IT helpdesk"},
        {"phase":"Day 1","task":"Get BOM Portal and Parts Database access","tip":"ServiceNow access request"},
        {"phase":"Week 1","task":"Complete safety & induction training","tip":"In Navigator"},
        {"phase":"Week 1","task":"Shadow first required parts validation","tip":"Buddy to include you"},
        {"phase":"Month 1","task":"Complete Parts BOM Validation Workflow training","tip":"In Navigator — mandatory"},
        {"phase":"Month 1","task":"Complete RPE Navigator onboarding path","tip":"~15h total"},
        {"phase":"Month 1","task":"First RPE validation sign-off","tip":"Buddy co-signs first 5"},
        {"phase":"Month 3","task":"EoP parts escalation process training","tip":"Critical for EoP projects"},
    ],
}

DEFAULT_WBS = [
    {"code":"T10-SE-001","project":"Bus Service Engineering — Standard","category":"SE","description":"Billable"},
    {"code":"T10-SE-002","project":"Bus Service Engineering — Electric","category":"SE","description":"Billable"},
    {"code":"T10-SE-003","project":"Warranty Investigation & Analysis","category":"SE","description":"Billable"},
    {"code":"T10-SPE-001","project":"Spare Parts Engineering — Standard","category":"SPE","description":"Billable"},
    {"code":"T10-SPE-002","project":"Parts Supersession Management","category":"SPE","description":"Billable"},
    {"code":"T10-TIE-001","project":"Technical Information — Service Manuals","category":"TIE","description":"Billable"},
    {"code":"T10-TIE-002","project":"PQE Review Activities","category":"TIE","description":"Billable"},
    {"code":"T10-SPIE-001","project":"Spare Parts Information — Catalogue","category":"SPIE","description":"Billable"},
    {"code":"T10-RPE-001","project":"Required Parts Engineering","category":"RPE","description":"Billable"},
    {"code":"T10-RPE-002","project":"EoP Parts Planning","category":"RPE","description":"Billable"},
    {"code":"T00-INT-001","project":"Internal meetings & coordination","category":"All","description":"Non-billable"},
    {"code":"T00-TRN-001","project":"Training & development","category":"All","description":"Non-billable"},
    {"code":"T00-ADM-001","project":"Admin, planning & reporting","category":"All","description":"Non-billable"},
    {"code":"T00-IMP-001","project":"Process improvement","category":"All","description":"Non-billable"},
]

DEFAULT_BUILDING_ACCESS = {
    "ARHK5 — Main Office": [
        {"name":"Main entrance (ground floor)","code":"4291","note":"Card + PIN. Valid 06:00-20:00 weekdays"},
        {"name":"Workshop & lab (B-level)","code":"7734","note":"⚠️ Safety induction required before first entry"},
        {"name":"Server room","code":"9981","note":"IT staff only — log visit in access register"},
        {"name":"Parking garage B","code":"5512","note":"Register vehicle at reception — free Mon-Fri"},
    ],
    "ARL — Arendal Site": [
        {"name":"Main gate ARL","code":"2291","note":"Valid 07:00-19:00"},
        {"name":"East entrance ARHK","code":"3356","note":"24h with access card"},
        {"name":"Canteen building","code":"1100","note":"Open access during lunch 11:00-13:00"},
    ],
    "Remote / Customer Sites": [
        {"name":"Temporary visitor pass","code":"RECEPTION","note":"Request 24h in advance via ServiceNow"},
    ],
}

GLOSSARY = {
    "PQE":   "Peer Quality Review — structured review of service instructions against Volvo authoring standards",
    "VST":   "Volvo Standard Time — certified time estimate database for service operations",
    "GRIPS": "Global Repair Information Publishing System — primary authoring tool for all Volvo service documentation",
    "TR":    "Technical Reference — numbered specification document cited in service instructions for torque specs etc.",
    "BOM":   "Bill of Materials — complete structured list of parts required to build or service a product",
    "ECO":   "Engineering Change Order — formal approval to implement an engineering change",
    "ECR":   "Engineering Change Request — formal request to initiate an engineering change",
    "SoP":   "Start of Production — date when a vehicle variant begins volume production",
    "EoP":   "End of Production — date when a vehicle variant ceases production",
    "FMEA":  "Failure Mode and Effects Analysis — structured method to identify potential failure risks",
    "PLM":   "Product Lifecycle Management — software platform managing product data through its lifecycle",
    "WFH":   "Working from Home",
    "HV":    "High Voltage — applies to electric bus systems requiring special safety procedures",
    "IP":    "Ingress Protection — rating for environmental sealing of components",
    "OEM":   "Original Equipment Manufacturer",
}

ACRONYMS = {
    "SE":"Service Engineer","SPE":"Spare Part Engineer","TIE":"Technical Information Engineer",
    "SPIE":"Spare Part Information Engineer","RPE":"Required Parts Engineer",
    "VB":"Volvo Buses","GOT":"Gothenburg","AMT":"After-Market & Technology",
    "SoP":"Start of Production","EoP":"End of Production","QG":"Quality Gate",
    "ECO":"Engineering Change Order","ECR":"Engineering Change Request",
    "BOM":"Bill of Materials","PLM":"Product Lifecycle Management",
    "FMEA":"Failure Mode and Effects Analysis","HV":"High Voltage",
    "VST":"Volvo Standard Time","PQE":"Peer Quality Review",
}

NEW_JOINER_INFO = {
    "Your buddy": "Assigned to support you for the first 3 months. First point of contact for any question — no question is too small or too obvious.",
    "Key systems access": "GRIPS, VST, Parts Portal and ServiceNow are standard. Request via ServiceNow → Access Management. Standard: 1-2 days. Elevated access: up to 5 days.",
    "Navigator training": "All mandatory training is in Navigator. Your onboarding path is auto-assigned on day 1. Complete within the timelines shown in your checklist.",
    "Time reporting": "Report time every Friday. Use WBS codes from the Time & WBS tab. Ask your buddy for your team's billing split for internal coordination time.",
    "HV Safety (Electric buses)": "⚠️ Mandatory before any work on electric buses: complete the HV safety briefing and carry your HV competency card at all times in workshop areas.",
    "Building access": "Your access card covers ARHK5 main entrance and the standard lab. Workshop access requires the safety induction — book via your team lead.",
    "Parking": "Register your vehicle plate at reception (ARHK5 ground floor). Free parking in Garage B — access code in the Buildings tab.",
    "Lunch": "Canteen on the ground floor, 11:00–13:00. Coffee machines on every floor. Kitchen on floor 3 — bring your own mug.",
    "Dress code": "Business casual in the office. Safety shoes and high-vis vest required in workshop, production and site visit areas.",
    "IT support": "ServiceNow for all IT requests. Urgent issues: IT helpdesk ext. 1234. Response SLA: 4h urgent, 24h standard, 5 days access requests.",
    "Key meetings": "Weekly team sync: Monday 09:00 (Teams). Department all-hands: bi-weekly Wednesday 09:00. Project standups: per project — your buddy will add you to relevant series.",
    "Personal development": "Review with your manager at 1 month, 3 months and 6 months. Keep your Navigator training current. Discuss certification goals in your first 1:1.",
}

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(page_title=APP_NAME, page_icon="🚌", layout="wide",
                   initial_sidebar_state="expanded")

# ─────────────────────────────────────────────────────────────────────────────
# DESIGN SYSTEM — CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* === DARK THEME === */
html, body, [data-testid="stAppViewContainer"],
[data-testid="stHeader"], .main {
    background-color: #080c14 !important;
    color: #e6edf3 !important;
}
[data-testid="stSidebar"] {
    background-color: #0d1117 !important;
    border-right: 1px solid #21262d !important;
}

/* Text — only target Streamlit's own markdown containers, not every div/span */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 { color: #e6edf3 !important; }
[data-testid="stCaptionContainer"] p  { color: #848d97 !important; }
[data-testid="stMetricValue"]          { color: #e6edf3 !important; font-weight: 700 !important; }
[data-testid="stMetricLabel"]          { color: #848d97 !important; }

/* Sidebar labels */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #e6edf3 !important; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p  { color: #848d97 !important; }

/* Radio / checkbox labels */
.stRadio    label span { color: #e6edf3 !important; }
.stCheckbox label span { color: #e6edf3 !important; }

/* === BUTTONS === */
.stButton > button {
    background-color: #21262d !important;
    color: #e6edf3 !important;
    border: 1px solid #30363d !important;
    border-radius: 6px !important;
    font-weight: 500 !important;
    transition: all 0.15s !important;
}
.stButton > button:hover {
    background-color: #30363d !important;
    border-color: #8b949e !important;
    color: #ffffff !important;
}
.stButton > button[kind="primary"] {
    background-color: #1f6feb !important;
    color: #ffffff !important;
    border-color: #388bfd !important;
}
.stButton > button[kind="primary"]:hover {
    background-color: #388bfd !important;
}

/* Link buttons */
.stLinkButton > a {
    background-color: #21262d !important;
    color: #58a6ff !important;
    border: 1px solid #30363d !important;
    border-radius: 6px !important;
    text-decoration: none !important;
}
.stLinkButton > a:hover {
    background-color: #1f6feb22 !important;
    border-color: #388bfd !important;
    color: #79c0ff !important;
}

/* === INPUTS === */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stDateInput > div > div > input,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
    background-color: #0d1117 !important;
    color: #e6edf3 !important;
    border: 1px solid #30363d !important;
    border-radius: 6px !important;
}
/* Placeholder text — must be visible in dark mode */
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder,
.stNumberInput > div > div > input::placeholder { color: #484f58 !important; opacity: 1 !important; }
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #388bfd !important;
    box-shadow: 0 0 0 3px #1f6feb22 !important;
}
/* Input label text */
.stTextInput label, .stTextArea label,
.stSelectbox label, .stDateInput label,
.stNumberInput label, .stSlider label { color: #848d97 !important; font-size: 0.8rem !important; }

/* Selectbox dropdown */
[data-baseweb="select"] [data-baseweb="popover"],
[data-baseweb="menu"] { background-color: #161b22 !important; border: 1px solid #30363d !important; }
[data-baseweb="menu"] [role="option"] { color: #e6edf3 !important; }
[data-baseweb="menu"] [role="option"]:hover { background-color: #21262d !important; }
[aria-selected="true"] { background-color: #1f6feb22 !important; }

/* === TABS === */
[data-baseweb="tab-list"] {
    background-color: transparent !important;
    border-bottom: 1px solid #21262d !important;
    gap: 0 !important;
}
[data-baseweb="tab"] {
    background-color: transparent !important;
    color: #848d97 !important;
    border-radius: 0 !important;
    padding: 8px 16px !important;
    border-bottom: 2px solid transparent !important;
    font-size: 0.875rem !important;
}
[data-baseweb="tab"]:hover { color: #e6edf3 !important; }
[aria-selected="true"][data-baseweb="tab"] {
    color: #f0883e !important;
    border-bottom-color: #f0883e !important;
}

/* === EXPANDERS === */
[data-testid="stExpander"] {
    background-color: #0d1117 !important;
    border: 1px solid #21262d !important;
    border-radius: 6px !important;
}
[data-testid="stExpander"] summary {
    color: #e6edf3 !important;
    font-weight: 500 !important;
}
[data-testid="stExpander"] summary:hover { color: #58a6ff !important; }

/* === CONTAINERS === */
[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"] {
    background-color: transparent !important;
}
div[data-testid="element-container"] > div[class*="stBorder"] {
    background-color: #0d1117 !important;
    border: 1px solid #21262d !important;
    border-radius: 8px !important;
}

/* === METRICS === */
[data-testid="metric-container"] {
    background-color: #0d1117 !important;
    border: 1px solid #21262d !important;
    border-radius: 8px !important;
    padding: 12px !important;
}
[data-testid="stMetricValue"] { color: #e6edf3 !important; font-weight: 700 !important; }
[data-testid="stMetricLabel"] { color: #848d97 !important; }
[data-testid="stMetricDelta"] { font-size: 0.8rem !important; }

/* === RADIO === */
.stRadio label { color: #e6edf3 !important; }
.stRadio [data-testid="stMarkdownContainer"] { color: #e6edf3 !important; }

/* === CHECKBOXES === */
.stCheckbox label { color: #e6edf3 !important; }

/* === ALERTS === */
.stAlert { border-radius: 6px !important; border: 1px solid !important; }
.stSuccess { background-color: #0f291e !important; border-color: #2ea043 !important; color: #3fb950 !important; }
.stInfo    { background-color: #0c1a2e !important; border-color: #1f6feb !important; color: #58a6ff !important; }
.stWarning { background-color: #271a00 !important; border-color: #9e6a03 !important; color: #d29922 !important; }
.stError   { background-color: #2a0f10 !important; border-color: #da3633 !important; color: #f85149 !important; }

/* === PROGRESS BAR === */
.stProgress > div > div > div { background-color: #1f6feb !important; border-radius: 4px !important; }
.stProgress > div > div { background-color: #21262d !important; border-radius: 4px !important; }

/* === POPOVER === */
[data-testid="stPopover"] div { background-color: #161b22 !important; border: 1px solid #30363d !important; }

/* === SCROLLBAR === */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #0d1117; }
::-webkit-scrollbar-thumb { background: #30363d; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #484f58; }

/* === SIDEBAR NAV === */
[data-testid="stSidebarNav"] { display: none; }

/* === CUSTOM CARD UTILITY === */
.vb-card {
    background: #0d1117;
    border: 1px solid #21262d;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 8px;
}
.vb-pill {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.03em;
}
.vb-stat {
    text-align: center;
    padding: 16px 8px;
    background: #0d1117;
    border: 1px solid #21262d;
    border-radius: 8px;
}
.vb-num { font-size: 2rem; font-weight: 800; line-height: 1; }
.vb-label { font-size: 0.72rem; color: #848d97; margin-top: 4px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
INIT = {
    "wizard_done": False, "user_role": ROLES[0], "user_mode": "experienced",
    "nickname": "", "exp_years": 0,
    "availability": {"emoji":"🏢","label":"In Office","note":"","until":TODAY},
    "checklist_progress": {}, "poll_votes": {}, "kb_search": "",
    "team": [dict(m) for m in DEMO_TEAM],
    "my_training": {t["name"]: random.randint(0,100) for t in TRAINING_CATALOG},
}
for k, v in INIT.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────────────────────────────────────
# COMPONENTS
# ─────────────────────────────────────────────────────────────────────────────
def progress_bar(pct, color="#1f6feb", height=6):
    return f"""<div style="background:#21262d;border-radius:{height}px;height:{height}px;overflow:hidden;margin-top:4px;">
        <div style="background:{color};width:{min(pct,100)}%;height:{height}px;border-radius:{height}px;transition:width 0.3s;"></div>
    </div>"""

def badge(text, color="#1f6feb", bg=None):
    bg = bg or color + "22"
    return f"<span style='background:{bg};color:{color};border:1px solid {color}44;border-radius:20px;padding:2px 10px;font-size:0.72rem;font-weight:600;'>{esc(text)}</span>"

def status_dot(color):
    return f"<span style='display:inline-block;width:8px;height:8px;border-radius:50%;background:{color};margin-right:6px;'></span>"

def health_color(h):
    if h >= 80: return "#2ea043"
    if h >= 60: return "#d29922"
    return "#f85149"

def sop_color(d):
    if d is None or d < 0: return "#484f58"
    if d <= 30:  return "#f85149"
    if d <= 90:  return "#d29922"
    return "#2ea043"

def priority_color(p):
    return {"Critical":"#f85149","High":"#f0883e","Medium":"#d29922","Low":"#2ea043"}.get(p,"#848d97")

# ─────────────────────────────────────────────────────────────────────────────
# WIZARD
# ─────────────────────────────────────────────────────────────────────────────
if not st.session_state["wizard_done"]:
    st.markdown(f"""
        <div style="max-width:540px;margin:60px auto 0;text-align:center;">
            <div style="font-size:3rem;margin-bottom:12px;">🚌</div>
            <div style="font-size:1.6rem;font-weight:800;color:#e6edf3;margin-bottom:4px;">{APP_NAME}</div>
            <div style="color:#848d97;font-size:0.9rem;margin-bottom:24px;">{APP_FULL}</div>
            <div style="background:#161b22;border:1px solid #d29922;border-radius:8px;
                        padding:10px 16px;font-size:0.82rem;color:#d29922;margin-bottom:24px;">
                🚧 Demo mode — no login or database required
            </div>
        </div>
    """, unsafe_allow_html=True)
    col = st.columns([1,2,1])[1]
    with col:
        with st.container(border=True):
            st.markdown("**Your profile**")
            nick  = st.text_input("Name / nickname", placeholder="e.g. Alex or SE1")
            role  = st.selectbox("Your role", ROLES)
            mode  = st.radio("Experience level",
                             ["🆕 New joiner", "⚡ Experienced"],
                             index=1, label_visibility="collapsed")
            exp   = st.slider("Years in role", 0, 15, 2) if mode.startswith("⚡") else 0
            if st.button("🚀 Enter hub", use_container_width=True, type="primary"):
                me   = {"name":nick.strip() or "Me","role":role,"emoji":"🏢","label":"In Office","note":"","until":TODAY,"skills":[],"training":60,"exp":exp}
                team = [m for m in st.session_state["team"] if m["name"] != (nick.strip() or "Me")]
                team.insert(0, me)
                st.session_state.update({
                    "wizard_done":True,"user_role":role,"nickname":nick.strip(),
                    "user_mode":"experienced" if mode.startswith("⚡") else "new_joiner",
                    "exp_years":exp,"team":team,
                    "availability":{"emoji":"🏢","label":"In Office","note":"","until":TODAY},
                })
                st.rerun()
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# RUNTIME VARS
# ─────────────────────────────────────────────────────────────────────────────
_role  = st.session_state["user_role"]
_rs    = rs(_role)
_mode  = st.session_state["user_mode"]
_nick  = st.session_state["nickname"] or _rs
_avail = st.session_state["availability"]
_prog  = st.session_state["checklist_progress"]
_tasks = DEFAULT_CHECKLIST.get(_rs, [])
_done  = sum(1 for t in _tasks if _prog.get(t["task"], False))
_total = len(_tasks)
_pct   = int(_done/_total*100) if _total else 0
_rc    = role_col(_role)

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
        <div style="padding:14px;background:linear-gradient(135deg,#0d1117,#161b22);
                    border:1px solid #30363d;border-radius:8px;margin-bottom:12px;">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
                <div style="width:36px;height:36px;border-radius:50%;background:{_rc};
                            display:flex;align-items:center;justify-content:center;
                            font-weight:800;font-size:0.9rem;color:#fff;">{esc(_rs[:2])}</div>
                <div>
                    <div style="font-weight:700;font-size:0.95rem;color:#e6edf3;">{esc(_nick)}</div>
                    <div style="font-size:0.72rem;color:#848d97;">{esc(_rs)}</div>
                </div>
            </div>
            <div style="display:flex;align-items:center;gap:6px;font-size:0.8rem;color:#848d97;">
                <span style="background:{AVAIL_COLOR.get(_avail['label'],'#6b7280')}22;
                             color:{AVAIL_COLOR.get(_avail['label'],'#6b7280')};
                             border:1px solid {AVAIL_COLOR.get(_avail['label'],'#6b7280')}44;
                             border-radius:20px;padding:2px 8px;font-size:0.72rem;">
                    {_avail['emoji']} {_avail['label']}
                </span>
                <span>{_mode.replace('_',' ').title()}</span>
            </div>
            {f'<div style="margin-top:8px;">{progress_bar(_pct,"#1f6feb",4)}<div style="font-size:0.7rem;color:#484f58;margin-top:3px;">{_pct}% onboarding complete</div></div>' if _mode=="new_joiner" else ""}
        </div>
    """, unsafe_allow_html=True)

    with st.expander(f"📍 My Status — {_avail['emoji']} {_avail['label']}", expanded=False):
        opts    = [f"{e} {l}" for e,l in AVAIL_OPTS]
        cur_idx = next((i for i,(e,l) in enumerate(AVAIL_OPTS) if l==_avail.get("label")),0)
        chosen  = st.selectbox("Status", opts, index=cur_idx, label_visibility="collapsed", key="avail_sel")
        note_v  = st.text_input("Note", value=_avail.get("note",""), placeholder="e.g. Meeting room 3B", key="avail_note")
        until_v = st.date_input("Until", value=date.today(), key="avail_until")
        if st.button("✅ Update status", use_container_width=True, type="primary", key="upd_avail"):
            idx    = opts.index(chosen)
            em, lb = AVAIL_OPTS[idx]
            new_a  = {"emoji":em,"label":lb,"note":note_v,"until":str(until_v)}
            st.session_state["availability"] = new_a
            team   = st.session_state["team"]
            for m in team:
                if m["name"] == _nick:
                    m.update({"emoji":em,"label":lb,"note":note_v,"until":str(until_v)})
            st.session_state["team"] = team
            st.rerun()

    sq = st.text_input("🔍 Global search", placeholder="Projects, parts, tools, glossary...",
                       label_visibility="collapsed", key="gsearch")
    if sq and len(sq.strip()) >= 2:
        q   = sq.strip().lower()
        res = []
        for term, defn in GLOSSARY.items():
            if q in term.lower() or q in defn.lower(): res.append(("📖",term,defn[:55],"Good to Know"))
        for acro, m in ACRONYMS.items():
            if q in acro.lower() or q in m.lower(): res.append(("🔑",acro,m[:55],"Good to Know"))
        for c in DEFAULT_WBS:
            if q in c["code"].lower() or q in c["project"].lower(): res.append(("⏱️",c["code"],c["project"][:55],"Time & WBS"))
        for site, blds in DEFAULT_BUILDING_ACCESS.items():
            for b in blds:
                if q in b["name"].lower() or q in b["code"].lower(): res.append(("🏢",b["name"],f"Code {b['code']}","Buildings"))
        for p in PROJECTS:
            if q in p["name"].lower(): res.append(("🚀",p["name"],f"SoP {p['sop']} · {p['phase']}","Projects"))
        for t in ENGINEERING_TOOLS:
            if q in t["name"].lower(): res.append(("🛠️",t["name"],t["desc"][:55],"Tools"))
        all_kb = KNOWLEDGE_BASE.get(_rs,[]) + KNOWLEDGE_BASE.get("All",[])
        for item in all_kb:
            if q in item["q"].lower() or q in item["a"].lower(): res.append(("🧠",item["q"][:50],item["a"][:55],"Knowledge Base"))
        if res:
            with st.container(border=True):
                st.caption(f"{len(res)} result(s)")
                for icon,title,snippet,dest in res[:6]:
                    st.markdown(f"<div style='padding:6px 0;border-bottom:1px solid #21262d;'>"
                                f"<div style='font-size:0.82rem;color:#e6edf3;font-weight:500;'>{icon} {esc(title)}</div>"
                                f"<div style='font-size:0.72rem;color:#848d97;'>{esc(snippet)}</div>"
                                f"<div style='font-size:0.68rem;color:#484f58;'>→ {esc(dest)}</div></div>",
                                unsafe_allow_html=True)
        else:
            st.caption("No results found")

    st.markdown("<div style='height:1px;background:#21262d;margin:12px 0;'></div>", unsafe_allow_html=True)

    _mode = st.session_state["user_mode"]
    if _mode == "experienced":
        _pages = ["🏠 Home","👥 Team","🚀 Projects & SoP","🛠️ Tools & Systems","🧠 Knowledge Base","🏢 Buildings & Access",
                  "⏱️ Time & WBS","🎓 Training Tracker","👔 Director's View"]
    else:
        _pages = ["🏠 Home","✅ My Onboarding","📚 New Joiner Guide","👥 Team",
                  "🚀 Projects & SoP","🛠️ Tools & Systems","🧠 Knowledge Base",
                  "🏢 Buildings & Access","⏱️ Time & WBS","🎓 Training Tracker","👔 Director's View"]
    page = st.radio("Navigation", _pages, label_visibility="collapsed", key="nav")

    st.markdown("<div style='height:1px;background:#21262d;margin:12px 0;'></div>", unsafe_allow_html=True)

    with st.popover("🔗 Quick Links", use_container_width=True):
        common = {"Navigator":"https://navigator.volvo.com","ServiceNow":"https://volvo.service-now.com","Teams":"https://teams.microsoft.com","Outlook":"https://outlook.office.com"}
        role_links = {"SE":{"GRIPS":"https://grips.volvo.com","VST":"https://vst.volvo.com","Warranty":"https://warranty.volvo.com"},
                      "SPE":{"Parts Portal":"https://parts.volvo.com","BOM Portal":"https://bom.volvo.com"},
                      "TIE":{"GRIPS":"https://grips.volvo.com","Acrolinx":"https://acrolinx.volvo.com"},
                      "SPIE":{"Parts Info":"https://parts.volvo.com"},"RPE":{"BOM Portal":"https://bom.volvo.com"}}
        st.caption("**Common**")
        for n,u in common.items(): st.link_button(f"🔗 {n}", u, use_container_width=True)
        if role_links.get(_rs):
            st.caption(f"**{_rs}**")
            for n,u in role_links[_rs].items(): st.link_button(f"🔗 {n}", u, use_container_width=True)

    sw = "⚡ Experienced" if _mode=="new_joiner" else "🆕 New Joiner"
    if st.button(f"Switch to {sw}", use_container_width=True):
        st.session_state["user_mode"] = "experienced" if _mode=="new_joiner" else "new_joiner"
        st.rerun()
    if st.button("🔄 Restart demo", use_container_width=True):
        for k in list(st.session_state.keys()): del st.session_state[k]
        st.rerun()
    st.markdown(f"<div style='text-align:center;font-size:0.65rem;color:#30363d;margin-top:8px;'>{APP_VERSION}</div>",unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: HOME
# ─────────────────────────────────────────────────────────────────────────────
if page == "🏠 Home":
    # Pinned alerts
    pinned = [n for n in NEWS if n.get("pin")]
    for n in pinned:
        tag_col = "#f85149" if n["tag"]=="Urgent" else "#d29922"
        st.markdown(f"""<div style="background:#161b22;border:1px solid {tag_col}44;border-left:3px solid {tag_col};
                        border-radius:6px;padding:10px 14px;margin-bottom:8px;display:flex;align-items:center;gap:12px;">
            <span style="color:{tag_col};font-size:0.8rem;font-weight:700;">⚑ {esc(n['tag'].upper())}</span>
            <span style="color:#e6edf3;font-size:0.85rem;">{esc(n['title'])} — {esc(n['body'][:100])}...</span>
        </div>""", unsafe_allow_html=True)

    # Hero
    on_call = ONCALL[0]
    upcoming_sop = sorted([p for p in PROJECTS if (days_until(p["sop"]) or -1) >= 0], key=lambda p: days_until(p["sop"]))
    critical_p   = [p for p in PROJECTS if p["status"]=="At risk"]
    st.markdown(f"""
        <div style="background:linear-gradient(135deg,#0d1117 0%,#0c1a2e 60%,#0d1117 100%);
                    border:1px solid #1f6feb44;border-radius:12px;padding:24px 28px;
                    margin-bottom:20px;position:relative;overflow:hidden;">
            <div style="position:absolute;top:-20px;right:-20px;width:120px;height:120px;
                        background:#1f6feb0a;border-radius:50%;"></div>
            <div style="font-size:0.72rem;font-weight:700;color:#58a6ff;letter-spacing:0.1em;margin-bottom:6px;">
                VOLVO BUSES — SPAE
            </div>
            <div style="font-size:1.5rem;font-weight:800;color:#e6edf3;margin-bottom:2px;">{APP_NAME}</div>
            <div style="font-size:0.82rem;color:#848d97;margin-bottom:16px;">{TODAY}</div>
            <div style="display:flex;gap:20px;flex-wrap:wrap;">
                <div class="vb-stat" style="min-width:90px;">
                    <div class="vb-num" style="color:{_rc};">{_rs}</div>
                    <div class="vb-label">Your role</div>
                </div>
                <div class="vb-stat" style="min-width:90px;">
                    <div class="vb-num" style="color:{AVAIL_COLOR.get(_avail['label'],'#6b7280')};">{_avail['emoji']}</div>
                    <div class="vb-label">{_avail['label']}</div>
                </div>
                <div class="vb-stat" style="min-width:90px;">
                    <div class="vb-num" style="color:{sop_color(days_until(upcoming_sop[0]['sop']) if upcoming_sop else None)};">{days_until(upcoming_sop[0]['sop']) if upcoming_sop else 'N/A'}</div>
                    <div class="vb-label">days to next SoP</div>
                </div>
                <div class="vb-stat" style="min-width:90px;">
                    <div class="vb-num" style="color:{'#f85149' if critical_p else '#2ea043'};">{len(critical_p)}</div>
                    <div class="vb-label">at-risk projects</div>
                </div>
                <div class="vb-stat" style="min-width:90px;">
                    <div class="vb-num" style="color:#e6edf3;">{_pct}%</div>
                    <div class="vb-label">onboarding</div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    left, mid, right = st.columns([2.2, 1.8, 1.8])

    with left:
        # News
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin-bottom:8px;'>LATEST NEWS</div>", unsafe_allow_html=True)
        for item in NEWS[:4]:
            tag_c = {"Urgent":"#f85149","IT":"#58a6ff","Training":"#a371f7","Quality":"#2ea043","Platform":"#f0883e","Metrics":"#d29922"}.get(item["tag"],"#848d97")
            st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:8px;
                            padding:12px 14px;margin-bottom:6px;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">
                    <div style="font-size:0.83rem;font-weight:600;color:#e6edf3;">{esc(item['title'])}</div>
                    <span style="background:{tag_c}22;color:{tag_c};border-radius:20px;padding:1px 8px;font-size:0.68rem;font-weight:600;white-space:nowrap;margin-left:8px;">{esc(item['tag'])}</span>
                </div>
                <div style="font-size:0.78rem;color:#848d97;">{esc(item['body'][:120])}{'...' if len(item['body'])>120 else ''}</div>
                <div style="font-size:0.68rem;color:#484f58;margin-top:4px;">📅 {item['date']}</div>
            </div>""", unsafe_allow_html=True)

        # Upcoming meetings
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>TODAY'S MEETINGS</div>", unsafe_allow_html=True)
        today_mtg = [m for m in MEETINGS if m["day"]==0]
        for m in today_mtg:
            roles_ok = "All" in m["attendees"] or _rs in m["attendees"]
            alpha    = "1" if roles_ok else "0.4"
            type_c   = {"⚠️ Urgent":"#f85149","📅 Regular":"#58a6ff","🔩 Engineering":"#d29922","👥 All-team":"#2ea043","✅ Quality":"#a371f7","🚀 Project":"#f0883e","📊 Strategy":"#e6edf3"}.get(m["type"],"#848d97")
            st.markdown(f"""<div style="display:flex;align-items:center;gap:10px;padding:8px 0;
                            border-bottom:1px solid #21262d;opacity:{alpha};">
                <div style="font-weight:700;font-size:0.85rem;color:#58a6ff;min-width:42px;">{m['time']}</div>
                <div style="flex:1;">
                    <div style="font-size:0.82rem;color:#e6edf3;">{esc(m['title'])}</div>
                    <div style="font-size:0.68rem;color:{type_c};">{m['type']}</div>
                </div>
            </div>""", unsafe_allow_html=True)

    with mid:
        # Project SoP strip
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin-bottom:8px;'>SoP COUNTDOWN</div>", unsafe_allow_html=True)
        for p in sorted(PROJECTS, key=lambda p: days_until(p["sop"]) if days_until(p["sop"]) is not None and days_until(p["sop"]) >= 0 else 9999):
            d   = days_until(p["sop"])
            sc  = sop_color(d)
            hc  = health_color(p["health"])
            if d is None: continue
            label = f"{d}d" if d >= 0 else "Done"
            st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-left:3px solid {sc};
                            border-radius:8px;padding:10px 12px;margin-bottom:6px;">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                    <div style="font-size:0.78rem;color:#e6edf3;font-weight:600;line-height:1.3;flex:1;margin-right:8px;">{esc(p['name'][:30])}{'...' if len(p['name'])>30 else ''}</div>
                    <div style="font-size:1.1rem;font-weight:800;color:{sc};white-space:nowrap;">{label}</div>
                </div>
                <div style="display:flex;align-items:center;gap:6px;margin-top:4px;">
                    <span style="font-size:0.68rem;color:#848d97;">{p['phase']}</span>
                    <span style="font-size:0.68rem;color:{hc};">● {p['health']}% health</span>
                </div>
                {progress_bar(p['health'], hc, 4)}
            </div>""", unsafe_allow_html=True)

        # On-call
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>ON-CALL</div>", unsafe_allow_html=True)
        for oc in ONCALL:
            wc = "#2ea043" if oc["week"]=="This week" else "#848d97"
            st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:6px;
                            padding:8px 12px;margin-bottom:4px;">
                <div style="display:flex;justify-content:space-between;">
                    <div>
                        <div style="font-size:0.82rem;font-weight:600;color:#e6edf3;">{esc(oc['name'])}</div>
                        <div style="font-size:0.7rem;color:#848d97;">{esc(rs(oc['role']))}</div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:0.68rem;color:{wc};font-weight:600;">{esc(oc['week'])}</div>
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)

    with right:
        # Team snapshot
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin-bottom:8px;'>TEAM TODAY</div>", unsafe_allow_html=True)
        team   = st.session_state["team"]
        counts = {}
        for m in team:
            until = m.get("until","")
            lb = m.get("label","Unknown") if not until or until >= TODAY else "Unknown"
            counts[lb] = counts.get(lb,0)+1
        for label, cnt in sorted(counts.items(), key=lambda x: -x[1]):
            e  = next((em for em,lb in AVAIL_OPTS if lb==label),"❓")
            ac = AVAIL_COLOR.get(label,"#6b7280")
            st.markdown(f"""<div style="display:flex;justify-content:space-between;align-items:center;
                            padding:7px 10px;background:{ac}11;border:1px solid {ac}22;
                            border-radius:6px;margin-bottom:4px;">
                <span style="font-size:0.8rem;color:#e6edf3;">{e} {esc(label)}</span>
                <span style="font-weight:700;color:{ac};font-size:0.85rem;">{cnt}</span>
            </div>""", unsafe_allow_html=True)

        # KPI mini
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>KEY METRICS</div>", unsafe_allow_html=True)
        for key, kpi in list(KPI_DATA.items())[:4]:
            ok    = kpi["value"] >= kpi["target"]
            kc    = "#2ea043" if ok else "#f85149"
            trend = f"{'↑' if kpi['trend']>0 else '↓'} {abs(kpi['trend'])}{kpi['unit']}"
            st.markdown(f"""<div style="display:flex;justify-content:space-between;align-items:center;
                            padding:6px 0;border-bottom:1px solid #21262d;">
                <div style="font-size:0.75rem;color:#848d97;">{kpi['icon']} {esc(kpi['label'])}</div>
                <div style="text-align:right;">
                    <span style="font-weight:700;color:{kc};font-size:0.85rem;">{kpi['value']}{kpi['unit']}</span>
                    <span style="font-size:0.68rem;color:{'#2ea043' if kpi['trend']>0 else '#f85149'};margin-left:4px;">{trend}</span>
                </div>
            </div>""", unsafe_allow_html=True)

        # Quick poll
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>TEAM PULSE</div>", unsafe_allow_html=True)
        poll  = {"q":"How is the team's overall workload this week?","opts":["🟢 Manageable","🟡 Busy","🔴 Overloaded"]}
        votes = st.session_state.get("poll_votes",{})
        if "pulse" in votes:
            opt_c = {"🟢 Manageable":"#2ea043","🟡 Busy":"#d29922","🔴 Overloaded":"#f85149"}.get(votes["pulse"],"#848d97")
            st.markdown(f"<div style='font-size:0.8rem;color:{opt_c};'>Voted: <strong>{votes['pulse']}</strong></div>",unsafe_allow_html=True)
        else:
            st.caption(poll["q"])
            for opt in poll["opts"]:
                if st.button(opt, key=f"pulse_{opt}", use_container_width=True):
                    st.session_state["poll_votes"]["pulse"] = opt
                    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TEAM
# ─────────────────────────────────────────────────────────────────────────────
elif page == "👥 Team":
    st.markdown("## 👥 Team")
    tab_avail, tab_skills = st.tabs(["📍 Availability","⚡ Skills Matrix"])

    with tab_avail:
        st.caption("Update your status in the sidebar. Status auto-expires on the 'until' date.")
        team   = st.session_state["team"]
        groups = {}
        for m in team:
            until = m.get("until","")
            label = m.get("label","Unknown") if not until or until >= TODAY else "Unknown"
            emoji = m.get("emoji","❓") if label != "Unknown" else "❓"
            groups.setdefault(label,[]).append({**m,"emoji":emoji,"label":label})

        for status in [l for _,l in AVAIL_OPTS]:
            members = groups.get(status,[])
            if not members: continue
            e  = next((em for em,lb in AVAIL_OPTS if lb==status),"❓")
            ac = AVAIL_COLOR.get(status,"#6b7280")
            st.markdown(f"<div style='font-size:0.72rem;font-weight:700;color:{ac};letter-spacing:0.08em;margin:16px 0 8px;'>{e} {status.upper()} ({len(members)})</div>", unsafe_allow_html=True)
            cols = st.columns(min(len(members),4))
            for i, m in enumerate(members):
                with cols[i%4]:
                    is_me   = m.get("name") == _nick
                    r_short = rs(m.get("role",""))
                    rc_m    = role_col(m.get("role",""))
                    note    = m.get("note","")
                    until   = m.get("until","")
                    border  = f"border:2px solid #1f6feb;" if is_me else f"border:1px solid #21262d;"
                    st.markdown(f"""<div style="background:#0d1117;{border}border-radius:8px;padding:12px;margin-bottom:6px;">
                        <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;">
                            <div style="width:28px;height:28px;border-radius:50%;background:{rc_m};
                                        display:flex;align-items:center;justify-content:center;
                                        font-size:0.7rem;font-weight:800;color:#fff;flex-shrink:0;">{esc(r_short[:2])}</div>
                            <div>
                                <div style="font-weight:600;color:#e6edf3;font-size:0.85rem;">{esc(m['name'])}{' 🫵' if is_me else ''}</div>
                                <div style="font-size:0.68rem;color:#848d97;">{esc(r_short)}</div>
                            </div>
                        </div>
                        {'<div style="font-size:0.75rem;color:#848d97;margin-top:4px;">📝 ' + esc(note) + '</div>' if note else ''}
                        {'<div style="font-size:0.68rem;color:#484f58;">Until ' + esc(until) + '</div>' if until and until > TODAY else ''}
                    </div>""", unsafe_allow_html=True)

        # Summary row
        st.markdown("---")
        counts = {}
        for m in team:
            until = m.get("until","")
            lb = m.get("label","Unknown") if not until or until >= TODAY else "Unknown"
            counts[lb] = counts.get(lb,0)+1
        cols = st.columns(max(len(counts),1))
        for i,(lb,cnt) in enumerate(sorted(counts.items())):
            e  = next((em for em,l in AVAIL_OPTS if l==lb),"❓")
            ac = AVAIL_COLOR.get(lb,"#6b7280")
            with cols[i]:
                st.markdown(f"<div class='vb-stat'><div class='vb-num' style='color:{ac};font-size:1.6rem;'>{cnt}</div><div class='vb-label'>{e} {lb}</div></div>",unsafe_allow_html=True)

    with tab_skills:
        st.caption("Skills overview for the team. In the full version this is self-maintained via profile settings.")
        all_skills = sorted(set(s for m in DEMO_TEAM for s in m.get("skills",[])))
        team = st.session_state["team"]
        header = "| Member | Role | " + " | ".join(all_skills[:8]) + " |"
        divider= "|---|---|" + "---|" * min(len(all_skills),8)
        rows = []
        for m in DEMO_TEAM:
            r_short = rs(m.get("role",""))
            rc_m = role_col(m.get("role",""))
            cells = [f"`{m['name']}`", f"<span style='color:{rc_m};'>{r_short}</span>"]
            for s in all_skills[:8]:
                cells.append("✅" if s in m.get("skills",[]) else "—")
            rows.append("| " + " | ".join(cells) + " |")
        st.markdown(header + "\n" + divider + "\n" + "\n".join(rows), unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: PROJECTS & SOP
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🚀 Projects & SoP":
    st.markdown("## 🚀 Projects & SoP")
    # Filter bar
    f1, f2, _ = st.columns([2,2,4])
    filt_phase  = f1.selectbox("Phase", ["All phases","Concept","Development","Validation","EoP"], label_visibility="collapsed", key="pf1")
    filt_status = f2.selectbox("Status", ["All statuses","On track","At risk","Complete"], label_visibility="collapsed", key="pf2")
    filtered = [p for p in PROJECTS
                if (filt_phase=="All phases" or p["phase"]==filt_phase)
                and (filt_status=="All statuses" or p["status"]==filt_status)]

    for p in filtered:
        d  = days_until(p["sop"])
        sc = sop_color(d)
        hc = health_color(p["health"])
        pc = priority_color(p["priority"])
        sc_status = {"On track":"#2ea043","At risk":"#f85149","Complete":"#848d97"}.get(p["status"],"#848d97")
        with st.container(border=True):
            c1, c2, c3 = st.columns([4,2,1])
            with c1:
                st.markdown(f"""
                    <div style="margin-bottom:8px;">
                        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
                            <span style="font-size:1rem;font-weight:700;color:#e6edf3;">{esc(p['name'])}</span>
                            {badge(p['priority'],pc)}
                            {badge(p['phase'],'#58a6ff')}
                            {badge(p['status'],sc_status)}
                        </div>
                        <div style="font-size:0.78rem;color:#848d97;">Bus type: <strong style='color:#e6edf3;'>{esc(p['bus_type'])}</strong> &nbsp;·&nbsp; Owner: <strong style='color:#e6edf3;'>{esc(p['owner'])}</strong></div>
                        <div style="font-size:0.78rem;color:#848d97;margin-top:2px;">SoP: <strong style='color:{sc};'>{p['sop']}</strong> &nbsp;·&nbsp; EoP: <strong style='color:#848d97;'>{p['eop']}</strong></div>
                    </div>
                """, unsafe_allow_html=True)
                # Milestones
                st.markdown("<div style='font-size:0.72rem;color:#848d97;margin-bottom:4px;'>MILESTONES</div>", unsafe_allow_html=True)
                ms_html = ""
                for ms in p["milestones"]:
                    ms_d = days_until(ms["date"])
                    ms_c = "#2ea043" if ms["done"] else (sop_color(ms_d) if ms_d is not None else "#848d97")
                    ms_ic= "✅" if ms["done"] else ("⏳" if ms_d is not None and ms_d >= 0 else "⚠️")
                    ms_html += f"<span style='margin-right:12px;font-size:0.75rem;color:{ms_c};'>{ms_ic} {esc(ms['name'])} <span style='color:#484f58;'>({ms['date']})</span></span>"
                st.markdown(ms_html, unsafe_allow_html=True)
            with c2:
                if d is not None and d >= 0:
                    st.markdown(f"""<div style="text-align:center;background:#0d1117;border:1px solid #21262d;
                                    border-radius:10px;padding:16px 8px;">
                        <div style="font-size:2.5rem;font-weight:900;color:{sc};line-height:1;">{d}</div>
                        <div style="font-size:0.72rem;color:#848d97;">days to SoP</div>
                    </div>""", unsafe_allow_html=True)
                elif d is not None and d < 0:
                    st.markdown(f"""<div style="text-align:center;background:#0d1117;border:1px solid #21262d;
                                    border-radius:10px;padding:16px 8px;">
                        <div style="font-size:1.2rem;font-weight:700;color:#484f58;">Launched</div>
                        <div style="font-size:0.72rem;color:#484f58;">{abs(d)}d ago</div>
                    </div>""", unsafe_allow_html=True)
            with c3:
                st.markdown(f"""<div style="text-align:center;background:#0d1117;border:1px solid #21262d;
                                border-radius:10px;padding:16px 8px;">
                    <div style="font-size:1.8rem;font-weight:800;color:{hc};line-height:1;">{p['health']}%</div>
                    <div style="font-size:0.72rem;color:#848d97;">health</div>
                </div>""", unsafe_allow_html=True)
            st.markdown(f"<div style='margin-top:8px;'>{progress_bar(p['health'],hc,6)}</div>",unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TOOLS & SYSTEMS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🛠️ Tools & Systems":
    st.markdown("## 🛠️ Tools & Systems")
    f1, f2 = st.columns([2,2])
    filt_type = f1.selectbox("Type", ["All","Core","Engineering","Quality","Training","Support","Communication"], label_visibility="collapsed", key="tf1")
    filt_role = f2.selectbox("My role only", ["Show all","My role only"], label_visibility="collapsed", key="tf2")

    grouped = {}
    for t in ENGINEERING_TOOLS:
        if filt_type != "All" and t["type"] != filt_type: continue
        if filt_role == "My role only" and "All" not in t["roles"] and _rs not in t["roles"]: continue
        grouped.setdefault(t["type"],[]).append(t)

    TYPE_ORDER = ["Core","Engineering","Quality","Training","Support","Communication"]
    TYPE_ICONS = {"Core":"⭐","Engineering":"🔩","Quality":"✅","Training":"🎓","Support":"🛟","Communication":"💬"}
    for ttype in TYPE_ORDER:
        tools = grouped.get(ttype,[])
        if not tools: continue
        st.markdown(f"<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>{TYPE_ICONS.get(ttype,'')} {ttype.upper()}</div>",unsafe_allow_html=True)
        cols = st.columns(min(len(tools),3))
        for i, t in enumerate(tools):
            with cols[i%3]:
                st_c = "#2ea043" if t["status"]=="Online" else "#d29922" if t["status"]=="Maintenance" else "#f85149"
                roles_ok = "All" in t["roles"] or _rs in t["roles"]
                alpha    = "1" if roles_ok else "0.4"
                st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:8px;
                                padding:14px;margin-bottom:8px;opacity:{alpha};">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:6px;">
                        <div style="font-weight:600;color:#e6edf3;font-size:0.9rem;">{esc(t['name'])}</div>
                        <span style="font-size:0.65rem;color:{st_c};white-space:nowrap;margin-left:8px;">{status_dot(st_c)}{t['status']}</span>
                    </div>
                    <div style="font-size:0.75rem;color:#848d97;margin-bottom:10px;">{esc(t['desc'])}</div>
                    <div style="display:flex;gap:4px;flex-wrap:wrap;">
                        {''.join([f"<span style='font-size:0.65rem;background:#21262d;color:#848d97;border-radius:4px;padding:1px 6px;'>{r}</span>" for r in t['roles']])}
                    </div>
                </div>""", unsafe_allow_html=True)
                if roles_ok:
                    st.link_button(f"Open {t['name'].split()[0]}", t["url"], use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: KNOWLEDGE BASE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🧠 Knowledge Base":
    st.markdown("## 🧠 Knowledge Base")
    st.caption("Role-specific technical Q&A and engineering best practices.")

    tab_kb, tab_gloss, tab_acro = st.tabs([f"🧠 {_rs} Q&A","📖 Glossary","🔑 Acronyms"])

    with tab_kb:
        sq = st.text_input("🔍 Search knowledge base", label_visibility="collapsed", placeholder="Search questions...", key="kbq")
        role_items = KNOWLEDGE_BASE.get(_rs, []) + KNOWLEDGE_BASE.get("All", [])
        filtered_kb = [item for item in role_items if not sq or sq.lower() in item["q"].lower() or sq.lower() in item["a"].lower()]
        if not filtered_kb:
            st.info("No results found — try different search terms.")
        for item in filtered_kb:
            with st.expander(f"❓ {item['q']}", expanded=False):
                st.markdown(item["a"])

    with tab_gloss:
        sq2 = st.text_input("🔍 Search glossary", label_visibility="collapsed", placeholder="Search...", key="gq2")
        for term, defn in GLOSSARY.items():
            if not sq2 or sq2.lower() in term.lower() or sq2.lower() in defn.lower():
                st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:6px;
                                padding:10px 14px;margin-bottom:6px;">
                    <div style="font-weight:700;color:#58a6ff;margin-bottom:3px;">{esc(term)}</div>
                    <div style="font-size:0.82rem;color:#848d97;">{esc(defn)}</div>
                </div>""", unsafe_allow_html=True)

    with tab_acro:
        sq3 = st.text_input("🔍 Search", label_visibility="collapsed", placeholder="Search...", key="aq3")
        cols = st.columns(2)
        for i,(acro,meaning) in enumerate(ACRONYMS.items()):
            if not sq3 or sq3.lower() in acro.lower() or sq3.lower() in meaning.lower():
                with cols[i%2]:
                    st.markdown(f"<div style='padding:4px 0;border-bottom:1px solid #21262d;'>"
                                f"<span style='color:#58a6ff;font-weight:700;'>{esc(acro)}</span>"
                                f"<span style='color:#848d97;font-size:0.8rem;'> — {esc(meaning)}</span></div>",
                                unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: BUILDINGS & ACCESS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🏢 Buildings & Access":
    st.markdown("## 🏢 Buildings & Access")
    for site, blds in DEFAULT_BUILDING_ACCESS.items():
        with st.expander(f"📍 {site}", expanded=True):
            for b in blds:
                has_warn = "⚠️" in b.get("note","")
                c1, c2, c3 = st.columns([3,1,4])
                c1.markdown(f"**{b['name']}**")
                c2.markdown(f"""<div style="background:#21262d;border-radius:4px;padding:2px 8px;
                                font-family:monospace;font-size:0.85rem;color:#e6edf3;display:inline-block;">
                                {esc(b['code'])}</div>""", unsafe_allow_html=True)
                if b.get("note"):
                    c3.markdown(f"<span style='font-size:0.8rem;color:{'#d29922' if has_warn else '#848d97'};'>{esc(b['note'])}</span>",unsafe_allow_html=True)
    st.info("🗺️ Building maps are uploaded via the Admin panel in the full version.")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TIME & WBS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "⏱️ Time & WBS":
    st.markdown("## ⏱️ Time & WBS Codes")
    f1, f2 = st.columns([2,2])
    filt   = f1.selectbox("Filter by role", ["All roles"]+[rs(r) for r in ROLES], label_visibility="collapsed", key="wbsf")
    sq     = f2.text_input("🔍 Search", label_visibility="collapsed", placeholder="Search code or project...", key="wbsq")
    billable    = [c for c in DEFAULT_WBS if c["description"]=="Billable"]
    nonbillable = [c for c in DEFAULT_WBS if c["description"]=="Non-billable"]
    def show_wbs(codes):
        for c in codes:
            if filt!="All roles" and c["category"] not in ("All",filt): continue
            if sq and sq.lower() not in c["code"].lower() and sq.lower() not in c["project"].lower(): continue
            rc_c = role_col(c["category"])
            is_mine = c["category"] == _rs or c["category"] == "All"
            st.markdown(f"""<div style="display:flex;align-items:center;gap:12px;padding:8px 0;
                            border-bottom:1px solid #21262d;{'opacity:0.5;' if not is_mine else ''}">
                <div style="font-family:monospace;font-size:0.82rem;color:#58a6ff;
                            background:#0c1a2e;border:1px solid #1f6feb44;border-radius:4px;
                            padding:2px 8px;white-space:nowrap;">{esc(c['code'])}</div>
                <div style="flex:1;font-size:0.85rem;color:#e6edf3;">{esc(c['project'])}</div>
                <span style="font-size:0.68rem;background:{rc_c}22;color:{rc_c};border-radius:4px;padding:1px 6px;white-space:nowrap;">{c['category']}</span>
            </div>""", unsafe_allow_html=True)
    t1,t2 = st.tabs(["💰 Billable","📋 Non-billable"])
    with t1: show_wbs(billable)
    with t2: show_wbs(nonbillable)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: TRAINING TRACKER
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🎓 Training Tracker":
    st.markdown("## 🎓 Training Tracker")
    st.caption("Mandatory and recommended training for your role. In the full version, completion syncs with Navigator.")
    my_training = st.session_state.get("my_training",{})
    role_courses = [t for t in TRAINING_CATALOG if "All" in t["roles"] or _rs in t["roles"]]
    mandatory    = [t for t in role_courses if t["mandatory"]]
    optional     = [t for t in role_courses if not t["mandatory"]]
    m_done  = sum(1 for t in mandatory if my_training.get(t["name"],0) >= 100)
    m_total = len(mandatory)
    pct_m   = int(m_done/m_total*100) if m_total else 0

    # Summary
    c1,c2,c3 = st.columns(3)
    with c1:
        with st.container(border=True):
            st.metric("Mandatory complete", f"{m_done}/{m_total}")
    with c2:
        with st.container(border=True):
            st.metric("Completion rate", f"{pct_m}%")
    with c3:
        with st.container(border=True):
            avg_all = int(sum(my_training.get(t["name"],0) for t in role_courses)/len(role_courses)) if role_courses else 0
            st.metric("Avg progress", f"{avg_all}%")
    st.markdown(f"<div style='margin-bottom:16px;'>{progress_bar(pct_m,'#1f6feb',8)}</div>",unsafe_allow_html=True)

    def show_training(courses, label):
        st.markdown(f"<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 8px;'>{label}</div>", unsafe_allow_html=True)
        for t in courses:
            prog  = my_training.get(t["name"], 0)
            done  = prog >= 100
            pc    = "#2ea043" if done else ("#1f6feb" if prog > 0 else "#484f58")
            label2= "✅ Complete" if done else (f"{prog}% in progress" if prog > 0 else "Not started")
            with st.container(border=True):
                c1, c2 = st.columns([4,2])
                with c1:
                    st.markdown(f"**{esc(t['name'])}**")
                    st.caption(f"⏱️ {t['duration']} &nbsp; {'🔁 Expires every ' + str(t['expires_months']) + 'mo' if t['expires_months'] else '📌 No expiry'}")
                with c2:
                    st.markdown(f"<div style='text-align:right;'><span style='color:{pc};font-size:0.82rem;font-weight:600;'>{label2}</span></div>",unsafe_allow_html=True)
                    # Demo: let user update progress
                    new_pct = st.slider("Progress", 0, 100, prog, 10, key=f"tr_{t['name'][:30]}", label_visibility="collapsed")
                    if new_pct != prog:
                        st.session_state["my_training"][t["name"]] = new_pct
                        st.rerun()
                st.markdown(f"<div style='margin-top:6px;'>{progress_bar(prog, pc, 4)}</div>", unsafe_allow_html=True)

    tab_mand, tab_opt = st.tabs(["⚡ Mandatory","📚 Optional"])
    with tab_mand: show_training(mandatory, "MANDATORY TRAINING")
    with tab_opt:  show_training(optional,  "OPTIONAL / RECOMMENDED")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: MY ONBOARDING (new joiner)
# ─────────────────────────────────────────────────────────────────────────────
elif page == "✅ My Onboarding":
    st.markdown(f"## ✅ My Onboarding — {_rs}")
    st.markdown(f"<div style='margin-bottom:16px;'>{progress_bar(_pct,'#1f6feb',8)}<div style='font-size:0.78rem;color:#848d97;margin-top:4px;'>{_done}/{_total} tasks complete · {_pct}%</div></div>",unsafe_allow_html=True)
    for phase in ["Day 1","Week 1","Month 1","Month 2","Month 3"]:
        pt = [t for t in _tasks if t["phase"]==phase]
        if not pt: continue
        ph_done = sum(1 for t in pt if _prog.get(t["task"],False))
        ph_pct  = int(ph_done/len(pt)*100)
        ph_c    = "#2ea043" if ph_pct==100 else "#1f6feb" if ph_pct>0 else "#484f58"
        with st.container(border=True):
            st.markdown(f"<div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;'>"
                        f"<span style='font-weight:700;color:#e6edf3;'>🗓️ {phase}</span>"
                        f"<span style='color:{ph_c};font-size:0.82rem;font-weight:600;'>{ph_done}/{len(pt)} · {ph_pct}%</span></div>",unsafe_allow_html=True)
            st.markdown(f"<div style='margin-bottom:10px;'>{progress_bar(ph_pct,ph_c,4)}</div>",unsafe_allow_html=True)
            for t in pt:
                checked = _prog.get(t["task"],False)
                new_val = st.checkbox(t["task"], value=checked, key=f"cl_{t['task'][:50]}")
                if new_val != checked:
                    _prog[t["task"]] = new_val
                    st.session_state["checklist_progress"] = _prog
                    st.rerun()
                if t.get("tip"): st.caption(f"💡 {t['tip']}")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: NEW JOINER GUIDE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "📚 New Joiner Guide":
    st.markdown(f"## 📚 New Joiner Guide — {_rs}")
    tab_info, tab_sys, tab_faq = st.tabs(["📋 Getting Started","🛠️ Key Systems","❓ FAQ"])

    with tab_info:
        for topic, info in NEW_JOINER_INFO.items():
            has_warn = "⚠️" in info
            bc = "#d2992211" if has_warn else "#0d1117"
            bc_border = "#d29922" if has_warn else "#21262d"
            st.markdown(f"""<div style="background:{bc};border:1px solid {bc_border};border-radius:8px;
                            padding:14px;margin-bottom:8px;">
                <div style="font-weight:700;color:#e6edf3;margin-bottom:4px;">{'⚠️ ' if has_warn else '📌 '}{esc(topic)}</div>
                <div style="font-size:0.82rem;color:#848d97;">{esc(info)}</div>
            </div>""", unsafe_allow_html=True)

    with tab_sys:
        my_tools = [t for t in ENGINEERING_TOOLS if "All" in t["roles"] or _rs in t["roles"]]
        for t in my_tools:
            st_c = "#2ea043" if t["status"]=="Online" else "#d29922"
            st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:8px;
                            padding:12px 14px;margin-bottom:6px;">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                        <div style="font-weight:600;color:#e6edf3;">{esc(t['name'])}</div>
                        <div style="font-size:0.75rem;color:#848d97;">{esc(t['desc'])}</div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:0.68rem;color:{st_c};">{status_dot(st_c)}{t['status']}</div>
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)

    with tab_faq:
        all_kb = KNOWLEDGE_BASE.get(_rs,[]) + KNOWLEDGE_BASE.get("All",[])
        for item in all_kb:
            with st.expander(f"❓ {item['q']}", expanded=False):
                st.markdown(item["a"])

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: DIRECTOR'S VIEW
# ─────────────────────────────────────────────────────────────────────────────
elif page == "👔 Director's View":
    if not st.session_state.get("director_unlocked"):
        st.markdown("## 👔 Director's View")
        st.markdown("""<div style="background:#0d1117;border:1px solid #21262d;border-radius:12px;
                    padding:32px;max-width:420px;margin:40px auto;text-align:center;">
            <div style="font-size:2rem;margin-bottom:12px;">🔒</div>
            <div style="font-size:1.1rem;font-weight:700;color:#e6edf3;margin-bottom:6px;">Director Access</div>
            <div style="font-size:0.82rem;color:#848d97;margin-bottom:20px;">Executive dashboard — restricted access</div>
        </div>""", unsafe_allow_html=True)
        col = st.columns([1,2,1])[1]
        with col:
            pw = st.text_input("Director password", type="password", placeholder="Enter password", label_visibility="collapsed")
            if st.button("🔓 Unlock", type="primary", use_container_width=True):
                if pw == "volvo2024":  # demo password
                    st.session_state["director_unlocked"] = True
                    st.rerun()
                else:
                    st.error("❌ Incorrect password.  (Demo: volvo2024)")
        st.stop()

    st.markdown(f"""<div style="background:linear-gradient(135deg,#0a0f1e,#0d1b2e);
                border:1px solid #1f6feb44;border-radius:12px;padding:20px 28px;margin-bottom:20px;">
        <div style="font-size:0.7rem;font-weight:700;color:#388bfd;letter-spacing:0.1em;margin-bottom:4px;">EXECUTIVE DASHBOARD</div>
        <div style="font-size:1.5rem;font-weight:800;color:#e6edf3;">👔 Director's View — {APP_FULL}</div>
        <div style="font-size:0.8rem;color:#848d97;margin-top:4px;">{TODAY} &nbsp;·&nbsp; Demo data</div>
    </div>""", unsafe_allow_html=True)

    # ── Row 1: Top-level headline metrics ────────────────────────────────────
    team = DEMO_TEAM
    active_projects = [p for p in PROJECTS if p["status"] != "Complete"]
    at_risk = [p for p in PROJECTS if p["status"] == "At risk"]
    avg_health = int(sum(p["health"] for p in active_projects) / len(active_projects)) if active_projects else 0
    role_counts = {}
    for m in team:
        r = rs(m["role"])
        role_counts[r] = role_counts.get(r, 0) + 1

    today_avail = {}
    for m in team:
        until = m.get("until", "")
        lb = m.get("label", "Unknown") if not until or until >= TODAY else "Unknown"
        today_avail[lb] = today_avail.get(lb, 0) + 1
    in_office = today_avail.get("In Office", 0)

    mandatory_courses = [t for t in TRAINING_CATALOG if t["mandatory"]]
    avg_training = int(sum(v for v in KPI_DATA.values() if "training" in list(KPI_DATA.keys())[list(KPI_DATA.values()).index(v)] or True) / len(KPI_DATA)) if KPI_DATA else 0

    # Headline row
    cols = st.columns(5)
    metrics = [
        ("Active Projects", len(active_projects), None, "#1f6feb"),
        ("At Risk", len(at_risk), None, "#f85149" if at_risk else "#2ea043"),
        ("Portfolio Health", f"{avg_health}%", None, health_color(avg_health)),
        ("In Office Today", f"{in_office}/{len(team)}", None, "#2ea043"),
        ("PQE Pass Rate", f"{KPI_DATA['pqe_pass_rate']['value']}%", None, "#2ea043" if KPI_DATA['pqe_pass_rate']['value'] >= KPI_DATA['pqe_pass_rate']['target'] else "#f85149"),
    ]
    for i, (label, value, _, color) in enumerate(metrics):
        with cols[i]:
            st.markdown(f"""<div style="background:#0d1117;border:1px solid #21262d;border-radius:8px;
                            padding:14px;text-align:center;">
                <div style="font-size:1.8rem;font-weight:800;color:{color};">{value}</div>
                <div style="font-size:0.72rem;color:#848d97;margin-top:4px;">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    left, right = st.columns([3, 2])

    with left:
        # ── Project portfolio ─────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin-bottom:10px;'>PROJECT PORTFOLIO</div>", unsafe_allow_html=True)
        for p in sorted(PROJECTS, key=lambda x: days_until(x["sop"]) if days_until(x["sop"]) is not None and days_until(x["sop"]) >= 0 else 9999):
            d  = days_until(p["sop"])
            sc = sop_color(d)
            hc = health_color(p["health"])
            pc = priority_color(p["priority"])
            sc_status = {"On track":"#2ea043","At risk":"#f85149","Complete":"#484f58"}.get(p["status"],"#848d97")
            days_label = f"{d}d" if d is not None and d >= 0 else "✅ Done"
            st.markdown(f"""<div style="background:#0d1117;border:1px solid {'#f8514944' if p['status']=='At risk' else '#21262d'};
                            border-radius:8px;padding:12px 14px;margin-bottom:6px;">
                <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:6px;">
                    <div style="font-size:0.85rem;font-weight:600;color:#e6edf3;flex:1;">{esc(p['name'])}</div>
                    <div style="display:flex;align-items:center;gap:8px;flex-shrink:0;">
                        {badge(p['priority'], pc)}
                        {badge(p['status'], sc_status)}
                        <span style="font-size:0.95rem;font-weight:800;color:{sc};min-width:36px;text-align:right;">{days_label}</span>
                    </div>
                </div>
                <div style="display:flex;align-items:center;gap:16px;">
                    <div style="flex:1;">{progress_bar(p['health'], hc, 5)}</div>
                    <div style="font-size:0.72rem;color:{hc};font-weight:600;white-space:nowrap;">{p['health']}% health</div>
                </div>
                <div style="font-size:0.7rem;color:#484f58;margin-top:4px;">{p['phase']} · {p['owner']} · SoP {p['sop']}</div>
            </div>""", unsafe_allow_html=True)

        # ── KPI summary ───────────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 10px;'>KEY PERFORMANCE INDICATORS</div>", unsafe_allow_html=True)
        for key, kpi in KPI_DATA.items():
            ok = kpi["value"] >= kpi["target"]
            kc = "#2ea043" if ok else "#f85149"
            tc = "#2ea043" if kpi["trend"] > 0 else "#f85149"
            st.markdown(f"""<div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #21262d;">
                <div style="font-size:1rem;">{kpi['icon']}</div>
                <div style="flex:1;">
                    <div style="font-size:0.78rem;color:#e6edf3;">{esc(kpi['label'])}</div>
                    {progress_bar(kpi['value'], kc, 4)}
                </div>
                <div style="text-align:right;min-width:80px;">
                    <div style="font-weight:700;color:{kc};font-size:0.9rem;">{kpi['value']}{kpi['unit']}</div>
                    <div style="font-size:0.65rem;color:{tc};">{'↑' if kpi['trend']>0 else '↓'}{abs(kpi['trend'])}{kpi['unit']} QoQ</div>
                </div>
            </div>""", unsafe_allow_html=True)

    with right:
        # ── Team headcount ────────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin-bottom:10px;'>HEADCOUNT BY ROLE</div>", unsafe_allow_html=True)
        for role_s, cnt in sorted(role_counts.items(), key=lambda x: -x[1]):
            rc_r = ROLE_COLOR.get(role_s, "#848d97")
            pct_r = int(cnt / len(team) * 100)
            st.markdown(f"""<div style="margin-bottom:8px;">
                <div style="display:flex;justify-content:space-between;margin-bottom:3px;">
                    <span style="font-size:0.78rem;color:#e6edf3;">{esc(role_s)}</span>
                    <span style="font-weight:700;color:{rc_r};font-size:0.82rem;">{cnt}</span>
                </div>
                {progress_bar(pct_r, rc_r, 5)}
            </div>""", unsafe_allow_html=True)

        # ── Team availability ─────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 10px;'>TEAM AVAILABILITY NOW</div>", unsafe_allow_html=True)
        for status, cnt in sorted(today_avail.items(), key=lambda x: -x[1]):
            e  = next((em for em, lb in AVAIL_OPTS if lb == status), "❓")
            ac = AVAIL_COLOR.get(status, "#6b7280")
            pct_a = int(cnt / len(team) * 100)
            st.markdown(f"""<div style="display:flex;align-items:center;gap:10px;padding:6px 0;border-bottom:1px solid #21262d;">
                <span style="font-size:1rem;">{e}</span>
                <div style="flex:1;">
                    <div style="font-size:0.75rem;color:#848d97;">{esc(status)}</div>
                    {progress_bar(pct_a, ac, 3)}
                </div>
                <span style="font-weight:700;color:{ac};font-size:0.85rem;">{cnt}</span>
            </div>""", unsafe_allow_html=True)

        # ── Milestones this month ─────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 10px;'>UPCOMING MILESTONES (30 days)</div>", unsafe_allow_html=True)
        ms_all = []
        for p in PROJECTS:
            for ms in p.get("milestones", []):
                d = days_until(ms["date"])
                if d is not None and 0 <= d <= 30 and not ms["done"]:
                    ms_all.append({"project": p["name"], "ms": ms["name"], "date": ms["date"], "days": d})
        ms_all.sort(key=lambda x: x["days"])
        if not ms_all:
            st.markdown("<div style='font-size:0.8rem;color:#484f58;'>No milestones in the next 30 days.</div>", unsafe_allow_html=True)
        for ms in ms_all[:6]:
            dc = sop_color(ms["days"])
            st.markdown(f"""<div style="padding:7px 0;border-bottom:1px solid #21262d;">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                        <div style="font-size:0.78rem;color:#e6edf3;">{esc(ms['ms'])}</div>
                        <div style="font-size:0.68rem;color:#484f58;">{esc(ms['project'][:30])}...</div>
                    </div>
                    <span style="font-weight:700;color:{dc};font-size:0.82rem;white-space:nowrap;">{ms['days']}d</span>
                </div>
            </div>""", unsafe_allow_html=True)

        # ── On-call ───────────────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 10px;'>ON-CALL SCHEDULE</div>", unsafe_allow_html=True)
        for oc in ONCALL:
            wc = "#2ea043" if oc["week"] == "This week" else "#484f58"
            st.markdown(f"""<div style="display:flex;justify-content:space-between;align-items:center;
                            padding:6px 0;border-bottom:1px solid #21262d;">
                <div>
                    <span style="font-size:0.82rem;color:#e6edf3;font-weight:600;">{esc(oc['name'])}</span>
                    <span style="font-size:0.72rem;color:#848d97;margin-left:6px;">{rs(oc['role'])}</span>
                </div>
                <span style="font-size:0.72rem;color:{wc};font-weight:600;">{esc(oc['week'])}</span>
            </div>""", unsafe_allow_html=True)

        # ── Pinned alerts ─────────────────────────────────────────────────────
        st.markdown("<div style='font-size:0.72rem;font-weight:700;color:#848d97;letter-spacing:0.08em;margin:16px 0 10px;'>ACTIVE ALERTS</div>", unsafe_allow_html=True)
        for n in [x for x in NEWS if x.get("pin")]:
            tag_c = "#f85149" if n["tag"] == "Urgent" else "#d29922"
            st.markdown(f"""<div style="background:{tag_c}11;border:1px solid {tag_c}33;border-radius:6px;
                            padding:8px 12px;margin-bottom:6px;">
                <div style="font-size:0.78rem;font-weight:600;color:{tag_c};">{esc(n['tag'])} — {esc(n['title'])}</div>
                <div style="font-size:0.72rem;color:#848d97;margin-top:2px;">{esc(n['body'][:80])}...</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.caption("🔒 Director's View — password protected. Demo password: `volvo2024`")
