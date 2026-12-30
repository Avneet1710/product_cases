from __future__ import annotations
import json, re, uuid
from io import BytesIO
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="QuoteOps | Commercial Property", page_icon="🏢", layout="wide")
DATA = Path("data")
DATA.mkdir(exist_ok=True)
STORE = DATA / "submissions.json"

st.markdown("""
<style>
.block-container{padding-top:1.2rem;padding-bottom:2rem;max-width:1500px}
.hero{background:linear-gradient(110deg,#10233f,#24577b);padding:24px 28px;border-radius:16px;color:#fff;margin-bottom:18px}
.hero h1{color:#fff;margin:0;font-size:2rem}.hero p{color:#dce8f2;margin:5px 0 0}
div[data-testid="stMetric"]{background:#f5f7fb;border:1px solid #e3e9f2;border-radius:12px;padding:12px 14px}
.muted{color:#64748b;font-size:.85rem}
</style>
<div class="hero"><h1>QuoteOps</h1><p>Commercial property submission intelligence · Standardise, assess, refer, quote</p></div>
""", unsafe_allow_html=True)

def utcnow():
    return datetime.now(timezone.utc)

def iso_now():
    return utcnow().isoformat()

def load_records():
    if STORE.exists():
        try:
            return json.loads(STORE.read_text())
        except Exception:
            return []
    return [
        {"id":"CP-2401","broker":"Northstar Risk Partners","insured":"Meridian Cold Storage Ltd","received":(utcnow()-timedelta(hours=5)).isoformat(),"status":"Ready for review","risk":"Standard","occupancy":"Warehouse","city":"Pune","documents":["submission.pdf","claims.xlsx"],"extracted":{"Named insured":"Meridian Cold Storage Ltd","Occupancy":"Cold storage warehouse","Construction":"Precast concrete","Year built":"2018","Fire protection":"Sprinklers + hydrants","Claims history":"2 claims; water damage 2024"},"confidence":{"Named insured":.99,"Occupancy":.97,"Construction":.91,"Year built":.99,"Fire protection":.82,"Claims history":.96},"sources":{"Named insured":"submission.pdf · p.1","Occupancy":"submission.pdf · p.3","Construction":"property_schedule.pdf · p.2","Year built":"property_schedule.pdf · p.2","Fire protection":"survey.pdf · p.5","Claims history":"claims.xlsx · rows 2–4"},"flags":[],"claims":[{"Date":"2024-08-11","Cause":"Water damage","Paid":"₹4,20,000","Status":"Closed"},{"Date":"2022-03-09","Cause":"Machinery breakdown","Paid":"₹1,85,000","Status":"Closed"}],"events":[]},
        {"id":"CP-2402","broker":"Atlas Commercial","insured":"Apex Plastics Works","received":(utcnow()-timedelta(hours=31)).isoformat(),"status":"Manager referral","risk":"Referral","occupancy":"Manufacturing","city":"Mumbai","documents":["submission.pdf","loss_runs.xlsx"],"extracted":{"Named insured":"Apex Plastics Works","Occupancy":"Plastic moulding","Construction":"Steel frame","Year built":"1994","Fire protection":"Portable extinguishers","Claims history":"Frequent fire-related losses"},"confidence":{"Named insured":.98,"Occupancy":.91,"Construction":.95,"Year built":.99,"Fire protection":.72,"Claims history":.87},"sources":{"Named insured":"submission.pdf · p.1","Occupancy":"submission.pdf · p.4","Construction":"survey.pdf · p.1","Year built":"survey.pdf · p.1","Fire protection":"survey.pdf · p.6","Claims history":"loss_runs.xlsx · rows 2–8"},"flags":["Combustible manufacturing occupancy — mandatory referral rule","Fire protection evidence below guideline","Adverse fire claims pattern"],"claims":[{"Date":"2025-01-02","Cause":"Fire","Paid":"₹35,00,000","Status":"Closed"},{"Date":"2023-11-13","Cause":"Fire","Paid":"₹21,00,000","Status":"Closed"}],"events":[]},
        {"id":"CP-2403","broker":"Summit Broking","insured":"Greenfield Retail Pvt Ltd","received":(utcnow()-timedelta(hours=12)).isoformat(),"status":"Data review","risk":"Incomplete","occupancy":"Retail","city":"Delhi","documents":["submission.pdf"],"extracted":{"Named insured":"Greenfield Retail Pvt Ltd","Occupancy":"Retail","Construction":"Masonry","Year built":"","Fire protection":"Fire alarm","Claims history":""},"confidence":{"Named insured":.99,"Occupancy":.96,"Construction":.88,"Year built":0,"Fire protection":.93,"Claims history":0},"sources":{"Named insured":"submission.pdf · p.1","Occupancy":"submission.pdf · p.2","Construction":"submission.pdf · p.5","Year built":"Not found","Fire protection":"submission.pdf · p.7","Claims history":"Not supplied"},"flags":["Year built missing","Claims history not supplied"],"claims":[],"events":[]}
    ]

if "records" not in st.session_state:
    st.session_state.records = load_records()
if "selected_id" not in st.session_state:
    st.session_state.selected_id = st.session_state.records[0]["id"] if st.session_state.records else None
records = st.session_state.records

def persist():
    STORE.write_text(json.dumps(records, indent=2, default=str))

def age_hours(rec):
    try:
        dt = datetime.fromisoformat(rec["received"])
        return max(0, (utcnow()-dt).total_seconds()/3600)
    except Exception:
        return 0

def log_event(rec, action, detail=""):
    rec.setdefault("events", []).append({"at":iso_now(),"action":action,"detail":detail})

def status_icon(status):
    return {"Manager referral":"🔴","Ready for review":"🟢","Data review":"🟠","Quoted":"✅","Processing":"🔵"}.get(status,"⚪")

def normalise_headers(df):
    synonyms = {
        "loss date":"Date","date of loss":"Date","claim date":"Date",
        "cause of loss":"Cause","loss description":"Cause","claim description":"Cause",
        "paid loss":"Paid amount","amount paid":"Paid amount","incurred":"Incurred amount",
        "claim status":"Status","policyholder":"Named insured","insured name":"Named insured",
        "business activity":"Occupancy","occupancy type":"Occupancy",
        "year of construction":"Year built","construction type":"Construction"
    }
    ren = {c:synonyms.get(str(c).strip().lower(),str(c).strip()) for c in df.columns}
    mapped = df.rename(columns=ren)
    return mapped, ren

def process_files(files, rec):
    extracted, confidence, sources, claims = {}, {}, {}, []
    for file in files:
        name = file.name
        suffix = Path(name).suffix.lower()
        if suffix in [".xlsx",".xls",".csv"]:
            try:
                df = pd.read_csv(file) if suffix==".csv" else pd.read_excel(file)
                mapped, ren = normalise_headers(df)
                claims = mapped.head(200).fillna("").to_dict(orient="records")
                sources["Claims / schedule"] = f"{name} · spreadsheet"
                extracted["Spreadsheet columns"] = ", ".join(mapped.columns.astype(str))
                confidence["Spreadsheet columns"] = .95
            except Exception as exc:
                log_event(rec,"File processing failed",f"{name}: {exc}")
        elif suffix == ".pdf":
            try:
                from pypdf import PdfReader
                reader = PdfReader(file)
                text = "\n".join((p.extract_text() or "") for p in reader.pages)
                patterns = {
                    "Named insured":r"(?:named insured|insured name|company name)\s*[:\-]\s*(.+)",
                    "Occupancy":r"(?:occupancy|business activity)\s*[:\-]\s*(.+)",
                    "Construction":r"(?:construction|building type)\s*[:\-]\s*(.+)",
                    "Year built":r"(?:year built|year of construction)\s*[:\-]\s*(\d{4})",
                    "Fire protection":r"(?:fire protection|sprinkler system|fire safety)\s*[:\-]\s*(.+)"
                }
                for field, pattern in patterns.items():
                    match = re.search(pattern,text,re.I)
                    if match:
                        extracted[field] = match.group(1).strip()[:180]
                        confidence[field] = .75
                        sources[field] = f"{name} · PDF text (verify page)"
                sources[name] = f"{len(reader.pages)} PDF pages"
            except ImportError:
                log_event(rec,"Parser unavailable","Install pypdf to parse PDF text; manual review remains available.")
            except Exception as exc:
                log_event(rec,"File processing failed",f"{name}: {exc}")
        else:
            sources[name] = "Image / attachment retained for manual review; photo hazard tagging is out of scope."
    rec.setdefault("extracted",{}).update(extracted)
    rec.setdefault("confidence",{}).update(confidence)
    rec.setdefault("sources",{}).update(sources)
    if claims:
        rec["claims"] = claims
    rec["status"] = "Ready for review" if extracted or claims else "Data review"
    log_event(rec,"Document processing completed",f"{len(extracted)} fields; {len(claims)} spreadsheet rows")

with st.sidebar:
    st.markdown("## QuoteOps")
    page = st.radio("Workspace",["Manager dashboard","Submission queue","Submission workbench","Document intelligence","Metrics & evaluation"])
    st.divider()
    st.caption("CASE 01 · STAGE 1 PROTOTYPE")
    st.caption("AI-assisted extraction and data normalisation; deterministic controls and human decisions.")
    st.caption("Synthetic examples · No live insurer integrations")

if page == "Manager dashboard":
    st.subheader("Manager dashboard")
    total = len(records)
    eligible = [r for r in records if r.get("eligible_for_quote", True)]
    quoted = [r for r in eligible if r.get("quote_issued_at")]
    def quote_elapsed_hours(item):
        try:
            start = datetime.fromisoformat(item["received"])
            end = datetime.fromisoformat(item["quote_issued_at"])
            return max(0, (end-start).total_seconds()/3600)
        except Exception:
            return None
    safe24 = [r for r in quoted if (quote_elapsed_hours(r) is not None and quote_elapsed_hours(r)<=24 and (r.get("risk")!="Referral" or r.get("referral_review")=="Approved"))]
    referral = sum(r["risk"]=="Referral" for r in records)
    safe_rate = len(safe24)/len(eligible)*100 if eligible else 0
    mean_age = sum(age_hours(r) for r in records)/total if total else 0
    a,b,c,d = st.columns(4)
    a.metric("Applications",total)
    b.metric("Safe 24-hour quote rate",f"{safe_rate:.0f}%","Planning target ≥80%")
    c.metric("Mandatory referrals",referral)
    d.metric("Average queue age",f"{mean_age:.1f}h")
    st.caption("Demo KPI: denominator is all records marked eligible; elapsed time runs from received_at to quote_issued_at. Production must ratify eligibility, clock rules and risk-control criteria. Seeded records are not actual performance.")
    left,right = st.columns([1.2,1])
    with left:
        st.markdown("#### Work in progress")
        status_names = ["Processing","Data review","Ready for review","Manager referral","Quoted"]
        frame = pd.DataFrame([{"Status":s,"Applications":sum(x["status"]==s for x in records)} for s in status_names])
        st.plotly_chart(px.bar(frame,x="Status",y="Applications",text_auto=True),use_container_width=True)
    with right:
        st.markdown("#### Queue ageing")
        age_df = pd.DataFrame([{"Application":r["id"],"Elapsed hours":round(age_hours(r),1),"Status":r["status"]} for r in records])
        if len(age_df):
            st.plotly_chart(px.bar(age_df,x="Application",y="Elapsed hours",color="Status"),use_container_width=True)
    st.markdown("#### Priority attention")
    for r in sorted(records,key=lambda x:(x["risk"]!="Referral",-age_hours(x)))[:6]:
        st.write(f"{status_icon(r['status'])} **{r['id']} · {r['insured']}** — {r['status']} · {age_hours(r):.1f}h elapsed")

elif page == "Submission queue":
    st.subheader("Underwriting submission queue")
    query = st.text_input("Search application, insured or broker")
    states = sorted(set(r["status"] for r in records))
    selected_states = st.multiselect("Status",states,default=states)
    view = [r for r in records if r["status"] in selected_states and (not query or query.lower() in (r["id"]+" "+r["insured"]+" "+r["broker"]).lower())]
    for r in sorted(view,key=lambda x:(x["risk"]!="Referral",-age_hours(x))):
        with st.container(border=True):
            x1,x2,x3,x4 = st.columns([2.6,1.3,1,.8])
            x1.markdown(f"**{r['id']} · {r['insured']}**")
            x1.caption(f"{r['broker']} · {r.get('occupancy','—')} · {r.get('city','—')}")
            x2.write(f"{status_icon(r['status'])} {r['status']}")
            x3.write(f"**{age_hours(r):.1f}h**")
            if x4.button("Open",key="open_"+r["id"]):
                st.session_state.selected_id = r["id"]
                st.rerun()
            if r.get("flags"):
                st.caption(" · ".join(r["flags"]))
    if not view:
        st.info("No submissions match the selected filters.")

elif page == "Submission workbench":
    st.subheader("Underwriter workbench")
    if not records:
        st.info("Create a submission in Document intelligence.")
    else:
        ids = [r["id"] for r in records]
        default = ids.index(st.session_state.selected_id) if st.session_state.selected_id in ids else 0
        selected = st.selectbox("Application",ids,index=default)
        st.session_state.selected_id = selected
        rec = next(r for r in records if r["id"]==selected)
        col1,col2 = st.columns([1.25,1])
        with col1:
            st.markdown(f"### {rec['insured']}")
            st.write(f"**Broker:** {rec['broker']}  ")
            st.write(f"**Received:** {datetime.fromisoformat(rec['received']).astimezone().strftime('%d %b %Y, %H:%M')}  ")
            st.write(f"**Attachments:** {', '.join(rec.get('documents',[])) or 'None attached'}")
            st.write(f"**Status:** {status_icon(rec['status'])} {rec['status']}")
            st.markdown("#### Extracted property information")
            with st.form("field_review"):
                edited = {}
                for field,value in rec.get("extracted",{}).items():
                    c1,c2,c3 = st.columns([1.1,1.5,.65])
                    c1.write(field)
                    edited[field] = c2.text_input(field,value=str(value),label_visibility="collapsed",key=f"{selected}_{field}")
                    conf = rec.get("confidence",{}).get(field,0)
                    c3.write(f"{conf:.0%}" if conf else "Missing")
                    if conf < .9:
                        st.caption(f"Validate against source: {rec.get('sources',{}).get(field,'Not available')}")
                reason = st.text_input("Correction note (required when changing a value)")
                save = st.form_submit_button("Save verified fields")
            if save:
                changed = []
                for field,new_value in edited.items():
                    old = rec["extracted"].get(field,"")
                    if str(new_value)!=str(old):
                        rec["extracted"][field] = new_value
                        rec.setdefault("confidence",{})[field] = 1.0
                        changed.append(f"{field}: {old} → {new_value}")
                if changed and not reason.strip():
                    st.error("Add a correction note before saving changed fields.")
                else:
                    if changed:
                        log_event(rec,"Field correction",reason+" | "+"; ".join(changed))
                        persist()
                        st.success("Verified field updates saved.")
            st.markdown("#### Claims history")
            if rec.get("claims"):
                st.dataframe(pd.DataFrame(rec["claims"]),hide_index=True,use_container_width=True)
            else:
                st.warning("No claims data attached or matched.")
        with col2:
            st.markdown("#### Risk and referral assessment")
            if rec.get("flags"):
                for flag in rec["flags"]:
                    st.error(flag)
            elif rec["risk"]=="Referral":
                st.error("Referral status set. Manager / risk approval is required.")
            else:
                st.success("No seeded referral flags. Validate using approved underwriting rules.")
            if rec["risk"]=="Referral":
                st.markdown("#### Manager / risk referral review")
                st.warning("Referral clearance is a human review gate. Clearing a referral only permits continued underwriting; it does not accept, bind or price the risk.")
                manager_action = st.radio("Manager action",["Approve referral for continued underwriting","Return for further risk information"],key=f"manager_action_{selected}")
                manager_reason = st.text_area("Manager / risk rationale",key=f"manager_reason_{selected}")
                if st.button("Record manager review",key=f"manager_save_{selected}",use_container_width=True):
                    if not manager_reason.strip():
                        st.error("Enter the manager's rationale before recording the review.")
                    else:
                        if manager_action.startswith("Approve"):
                            rec["referral_review"]="Approved"
                            rec["status"]="Ready for review"
                        else:
                            rec["referral_review"]="More information required"
                            rec["status"]="Data review"
                        log_event(rec,"Manager referral review",manager_action+" | "+manager_reason)
                        persist()
                        st.success("Manager referral review recorded.")
            st.markdown("#### Underwriter decision")
            decision = st.radio("Decision",["Continue standard review","Refer to manager / risk","Return for information","Prepare quote"],key=f"decision_{selected}")
            rationale = st.text_area("Decision rationale / override evidence",key=f"reason_{selected}")
            if st.button("Save decision",type="primary",use_container_width=True):
                if decision=="Refer to manager / risk":
                    rec["status"],rec["risk"]="Manager referral","Referral"
                    rec["referral_review"]="Pending"
                elif decision=="Return for information":
                    rec["status"]="Data review"
                elif decision=="Prepare quote":
                    if rec["risk"]=="Referral" and rec.get("referral_review")!="Approved":
                        st.error("Manager / risk referral clearance is required before quote preparation.")
                        st.stop()
                    rec["status"]="Ready for review"
                else:
                    if rec["risk"]=="Referral" and rec.get("referral_review")!="Approved":
                        st.error("Manager / risk referral clearance is still required.")
                        st.stop()
                    rec["status"]="Ready for review"
                log_event(rec,"Underwriter decision",decision+" | "+rationale)
                persist()
                st.success("Decision recorded in the prototype audit trail.")
            st.markdown("#### Quote issuance tracking")
            st.caption("Record issuance only after an underwriter has produced the quote in the insurer's existing rating / policy system. QuoteOps does not calculate or bind terms.")
            referral_cleared = rec["risk"]!="Referral" or rec.get("referral_review")=="Approved"
            if rec.get("quote_issued_at"):
                elapsed = quote_elapsed_hours(rec)
                st.success(f"Quote recorded as issued · {elapsed:.1f} hours from submission" if elapsed is not None else "Quote issued timestamp recorded.")
            elif rec["status"]=="Ready for review" and referral_cleared:
                if st.button("Record quote issued externally",key=f"quote_issued_{selected}",use_container_width=True):
                    rec["quote_issued_at"]=iso_now()
                    rec["status"]="Quoted"
                    log_event(rec,"Quote issued","Issued in external rating / policy system; timestamp recorded in QuoteOps.")
                    persist()
                    st.success("Quote issuance timestamp recorded.")
            else:
                st.caption("Quote issuance is locked until the submission is ready and any referral is cleared.")
            st.markdown("#### Audit trail")
            for event in reversed(rec.get("events",[])[-10:]):
                st.caption(f"{event['at'][:19]} · {event['action']} · {event['detail']}")

elif page == "Document intelligence":
    st.subheader("Document intake and normalisation")
    st.info("The Stage 1 case focuses on standardising broker-supplied documents. This local upload control is a prototype aid, not a designed broker portal.")
    with st.form("new_submission"):
        broker = st.text_input("Broker")
        insured = st.text_input("Named insured")
        uploads = st.file_uploader("Attach files",type=["pdf","xlsx","xls","csv","png","jpg","jpeg"],accept_multiple_files=True)
        create = st.form_submit_button("Create submission",type="primary")
    if create:
        if not broker.strip() or not insured.strip():
            st.error("Broker and named insured are required.")
        else:
            app_id = "CP-"+uuid.uuid4().hex[:6].upper()
            rec = {"id":app_id,"broker":broker,"insured":insured,"received":iso_now(),"status":"Processing","risk":"Unassessed","eligible_for_quote":True,"occupancy":"","city":"","documents":[f.name for f in uploads],"extracted":{},"confidence":{},"sources":{},"flags":[],"claims":[],"events":[]}
            folder = DATA/app_id
            folder.mkdir(exist_ok=True)
            for file in uploads:
                safe = re.sub(r"[^A-Za-z0-9._-]","_",file.name)
                (folder/safe).write_bytes(file.getvalue())
            log_event(rec,"Submission received",f"{len(uploads)} attachment(s)")
            records.append(rec)
            st.session_state.selected_id = app_id
            persist()
            st.success(f"Created {app_id}. Select it below to process and review.")
    st.divider()
    st.markdown("#### Process a submission")
    if records:
        app_id = st.selectbox("Application to process",[r["id"] for r in records])
        if st.button("Run baseline extraction and mapping",type="primary"):
            rec = next(r for r in records if r["id"]==app_id)
            folder = DATA/app_id
            files = []
            for path in folder.glob("*") if folder.exists() else []:
                handle = BytesIO(path.read_bytes())
                handle.name = path.name
                files.append(handle)
            process_files(files,rec)
            persist()
            st.success("Baseline processing finished. Validate every value against its source in the workbench.")
            if rec.get("extracted"):
                st.dataframe(pd.DataFrame([{"Field":k,"Extracted value":v,"Confidence":rec.get("confidence",{}).get(k,0),"Source":rec.get("sources",{}).get(k,"")} for k,v in rec["extracted"].items()]),hide_index=True,use_container_width=True)
    else:
        st.caption("No submissions available yet.")

elif page == "Metrics & evaluation":
    st.subheader("Evaluation scorecard")
    targets = pd.DataFrame([
        ["Critical-field extraction accuracy","≥98%","Labelled submission test set"],
        ["All-field extraction accuracy","≥95%","Labelled submission test set"],
        ["Document classification accuracy","≥95%","By document type"],
        ["Broker column mapping accuracy","≥95%","By broker template"],
        ["Claims matching accuracy","≥98%","Human-verified property match"],
        ["High-risk referral recall","≥98%","Safety guardrail"],
        ["Referral precision","≥85%","Avoid excessive false referrals"],
        ["Processing time","≤2 min","Per submission under agreed load"],
        ["Safe 24-hour quote rate","≥80%","North-star outcome"],
        ["Mandatory referral compliance","100%","No automated bypass"]
    ],columns=["Metric","Planning target","Evaluation method"])
    st.dataframe(targets,hide_index=True,use_container_width=True)
    st.caption("Targets are provisional PRD targets. This prototype does not claim model accuracy or insurer performance.")
    events = [e for r in records for e in r.get("events",[])]
    names = ["Submission received","Document processing completed","Field correction","Underwriter decision"]
    counts = pd.DataFrame([{"Event":n,"Count":sum(e["action"]==n for e in events)} for n in names])
    st.markdown("#### Instrumented prototype events")
    st.plotly_chart(px.bar(counts,x="Event",y="Count"),use_container_width=True)
    audit = [{"application_id":r["id"],"insured":r["insured"],"broker":r["broker"],"status":r["status"],"risk":r["risk"],"received":r["received"],"events":json.dumps(r.get("events",[]))} for r in records]
    st.download_button("Export application and audit log",pd.DataFrame(audit).to_csv(index=False).encode(),"quoteops_audit_log.csv","text/csv")

st.divider()
st.markdown('<p class="muted">QuoteOps prototype · Repository source contains design documents, not production models or datasets. Synthetic examples and baseline parsers only. No live OCR/LLM, claims, catastrophe model or insurer rating integrations. No automated approval, decline, pricing or photo hazard tagging. Underwriters retain all decisions.</p>',unsafe_allow_html=True)
