"""Streamlit UI for the Intelligent Recruitment System (pink and white theme, animated background)."""
import os
import re
import tempfile

import streamlit as st

from graph import app_graph

SAMPLE_CV = "data/cvs/sample_cv.pdf"
SAMPLE_JOB = "data/jobs/job_data_scientist.txt"

st.set_page_config(page_title="Intelligent Recruitment System", page_icon="💖", layout="wide")

CSS = """
<style>
:root { --pink:#E91E8C; --pink-dark:#C2127A; --pink-light:#FDF2F8; --pink-border:#FBCFE8; }

.hero {
    background: linear-gradient(135deg, #E91E8C 0%, #F472B6 60%, #F9A8D4 100%);
    padding: 2.2rem 2.4rem; border-radius: 22px; color: white; margin-bottom: 1.6rem;
    box-shadow: 0 10px 30px rgba(233,30,140,.25);
}
.hero h1 { color: white; margin: 0; font-size: 2.3rem; }
.hero p { color: #FFE4F1; margin: .5rem 0 0 0; font-size: 1.05rem; }

.card-title { color: var(--pink-dark); font-weight: 700; font-size: 1.2rem; margin-bottom: .3rem; }

.stButton > button, .stDownloadButton > button {
    background: var(--pink); color: white; border: none; border-radius: 12px;
    padding: .6rem 1.6rem; font-weight: 600; transition: all .2s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: var(--pink-dark); color: white; transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(233,30,140,.35);
}
div[data-testid="stFileUploader"] section {
    background: var(--pink-light); border: 2px dashed #F9A8D4; border-radius: 14px;
}
textarea { border-radius: 14px !important; }
section[data-testid="stSidebar"] { background: var(--pink-light); }
button[data-baseweb="tab"][aria-selected="true"] { color: var(--pink-dark); }

.gauge {
    width: 190px; height: 190px; border-radius: 50%; margin: auto;
    background: conic-gradient(var(--pink) calc(var(--p) * 1%), var(--pink-border) 0);
    display: grid; place-items: center; box-shadow: 0 8px 24px rgba(233,30,140,.25);
}
.gauge-in {
    width: 150px; height: 150px; border-radius: 50%; background: white;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
}
.gauge-in span { font-size: 2.6rem; font-weight: 800; color: var(--pink-dark); line-height: 1; }
.gauge-in small { color: #9D5C7F; }

.badge {
    display: inline-block; padding: .5rem 1.4rem; border-radius: 999px; color: white;
    font-weight: 700; font-size: 1.15rem; margin: .8rem 0;
}

.bar-label { display: flex; justify-content: space-between; font-weight: 600; color: #3B1D2E; margin-top: .6rem; }
.bar { background: var(--pink-border); border-radius: 999px; height: 12px; overflow: hidden; }
.bar > div { background: linear-gradient(90deg, #F472B6, var(--pink)); height: 100%; border-radius: 999px; }

.chip { display: inline-block; padding: .3rem .9rem; border-radius: 999px; margin: .2rem .25rem .2rem 0; font-size: .9rem; font-weight: 600; }
.chip-ok   { background: #DCFCE7; color: #166534; }
.chip-part { background: #FEF3C7; color: #92400E; }
.chip-miss { background: #FEE2E2; color: #991B1B; }
.chip-nice { background: #FCE7F3; color: var(--pink-dark); }

/* ---------- Animated background ---------- */
.stApp {
    background: linear-gradient(-45deg, #FFFFFF, #FDF2F8, #FCE7F3, #FFFFFF, #FBCFE8);
    background-size: 400% 400%;
    animation: bgShift 18s ease infinite;
}
@keyframes bgShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.bubbles { position: fixed; inset: 0; overflow: hidden; z-index: 0; pointer-events: none; }
.bubbles span {
    position: absolute; bottom: -120px; display: block; border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, rgba(255,255,255,.9), rgba(244,114,182,.35));
    animation: floatUp linear infinite;
}
.bubbles span:nth-child(1) { left: 5%;  width: 60px;  height: 60px;  animation-duration: 16s; }
.bubbles span:nth-child(2) { left: 18%; width: 25px;  height: 25px;  animation-duration: 11s; animation-delay: 2s; }
.bubbles span:nth-child(3) { left: 30%; width: 90px;  height: 90px;  animation-duration: 22s; animation-delay: 1s; }
.bubbles span:nth-child(4) { left: 45%; width: 35px;  height: 35px;  animation-duration: 13s; animation-delay: 4s; }
.bubbles span:nth-child(5) { left: 58%; width: 70px;  height: 70px;  animation-duration: 19s; }
.bubbles span:nth-child(6) { left: 70%; width: 30px;  height: 30px;  animation-duration: 12s; animation-delay: 3s; }
.bubbles span:nth-child(7) { left: 82%; width: 80px;  height: 80px;  animation-duration: 21s; animation-delay: 5s; }
.bubbles span:nth-child(8) { left: 93%; width: 40px;  height: 40px;  animation-duration: 15s; animation-delay: 1s; }
@keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg);        opacity: 0; }
    10%  { opacity: 1; }
    100% { transform: translateY(-115vh) rotate(360deg); opacity: 0; }
}

.hearts { position: fixed; inset: 0; overflow: hidden; z-index: 0; pointer-events: none; }
.hearts span {
    position: absolute; bottom: -60px; color: #F472B6; opacity: .5;
    animation: heartUp linear infinite;
}
.hearts span:nth-child(1) { left: 12%; font-size: 22px; animation-duration: 14s; }
.hearts span:nth-child(2) { left: 38%; font-size: 30px; animation-duration: 18s; animation-delay: 3s; }
.hearts span:nth-child(3) { left: 63%; font-size: 20px; animation-duration: 12s; animation-delay: 6s; }
.hearts span:nth-child(4) { left: 88%; font-size: 28px; animation-duration: 17s; animation-delay: 1s; }
@keyframes heartUp {
    0%   { transform: translateY(0) translateX(0);       opacity: 0; }
    15%  { opacity: .6; }
    50%  { transform: translateY(-55vh) translateX(25px); }
    100% { transform: translateY(-110vh) translateX(-15px); opacity: 0; }
}

section.main > div, [data-testid="stMain"] .block-container { position: relative; z-index: 1; }
.hero { animation: heroIn .8s ease both; }
@keyframes heroIn { from { opacity: 0; transform: translateY(-18px); } to { opacity: 1; transform: translateY(0); } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

st.markdown(
    """
    <div class="bubbles"><span></span><span></span><span></span><span></span>
    <span></span><span></span><span></span><span></span></div>
    <div class="hearts"><span>💖</span><span>💗</span><span>💕</span><span>💖</span></div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>💖 Intelligent Recruitment System</h1>
        <p>Multi-agent system (LangGraph + RAG): CV analysis, job analysis, skill matching and report.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

NODE_LABELS = {
    "load_cv": "📥 Reading the CV (PDF parser)",
    "cv_analyzer": "👤 Agent 1: CV Analyzer",
    "job_analyzer": "💼 Agent 2: Job Analyzer",
    "matcher": "🧮 Agent 3: Skill Matcher (RAG + scoring)",
    "report_generator": "📝 Agent 4: Report Generator",
}
BADGE_COLORS = {"Hire": "#16A34A", "Interview": "#E91E8C", "Reject": "#6B7280"}


def chips(items, css_class: str, empty: str = "None") -> str:
    """HTML chips for a list of skills."""
    if not items:
        return f'<span style="color:#9CA3AF">{empty}</span>'
    return "".join(f'<span class="chip {css_class}">{i}</span>' for i in items)


def bar(label: str, value: float) -> str:
    """HTML progress bar."""
    return (
        f'<div class="bar-label"><span>{label}</span><span>{value:.0f} / 100</span></div>'
        f'<div class="bar"><div style="width:{min(value, 100)}%"></div></div>'
    )


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("### 🚀 Quick demo")
    if st.button("Load sample CV + job offer", use_container_width=True):
        if os.path.exists(SAMPLE_JOB) and os.path.exists(SAMPLE_CV):
            with open(SAMPLE_JOB, encoding="utf-8") as f:
                st.session_state["job_text"] = f.read()
            st.session_state["use_sample"] = True
        else:
            st.error("Run make_sample_data.py first.")

    st.markdown("---")
    st.markdown("### 🤖 How it works")
    st.markdown(
        "1. **Agent 1** reads the CV\n"
        "2. **Agent 2** reads the job offer\n"
        "3. **Agent 3** compares skills with a RAG skills taxonomy and computes the score\n"
        "4. **Agent 4** writes the report\n\n"
        "Orchestrated with **LangGraph**, powered by a local LLM."
    )
    st.markdown("---")
    st.markdown("### ⚖️ Fairness")
    st.caption(
        "The score uses only skills (50%), experience (30%) and education (20%). "
        "Gender, age and nationality are never used."
    )

# ---------- Inputs ----------
col_cv, col_job = st.columns(2, gap="large")

with col_cv:
    st.markdown('<div class="card-title">1. Candidate CV</div>', unsafe_allow_html=True)
    cv_file = st.file_uploader("Upload the CV (PDF)", type=["pdf"])
    if cv_file is None and st.session_state.get("use_sample"):
        st.info("📎 Using the sample CV: sample_cv.pdf")
    elif cv_file is not None:
        st.session_state["use_sample"] = False

with col_job:
    st.markdown('<div class="card-title">2. Job offer</div>', unsafe_allow_html=True)
    job_text = st.text_area("Paste the job offer here", height=250, key="job_text")

# ---------- Analysis ----------
if st.button("✨ Analyze the match", type="primary"):
    use_sample = cv_file is None and st.session_state.get("use_sample")
    if cv_file is None and not use_sample:
        st.warning("Please upload a CV in PDF format (or load the sample).")
    elif not job_text.strip():
        st.warning("Please paste the job offer.")
    else:
        tmp_path = None
        final: dict = {}
        try:
            if use_sample:
                cv_path = SAMPLE_CV
            else:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(cv_file.getbuffer())
                    tmp_path = cv_path = tmp.name

            with st.status("The 4 agents are working (1-3 minutes)...", expanded=True) as status:
                for update in app_graph.stream(
                    {"cv_path": cv_path, "job_text": job_text}, stream_mode="updates"
                ):
                    for node, out in update.items():
                        out = out or {}
                        final.update(out)
                        icon = "❌" if out.get("error") else "✅"
                        st.write(f"{icon} {NODE_LABELS.get(node, node)}")
                if final.get("error"):
                    status.update(label="Analysis stopped", state="error")
                else:
                    status.update(label="Analysis completed", state="complete", expanded=False)
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
        st.session_state["result"] = final
        st.session_state["celebrated"] = False

# ---------- Results ----------
result = st.session_state.get("result")
if result:
    if result.get("error"):
        st.error(f"The analysis stopped: {result['error']}")
    else:
        match = result["match_result"]
        report = result["report"]
        rec = re.search(r"Recommendation: \*\*(\w+)\*\*", report)
        label = rec.group(1) if rec else "Interview"

        if label == "Hire" and not st.session_state.get("celebrated"):
            st.balloons()
            st.session_state["celebrated"] = True

        st.markdown("## 📊 Results")
        left, right = st.columns([1, 2], gap="large")
        with left:
            st.markdown(
                f'<div class="gauge" style="--p:{match.score}"><div class="gauge-in">'
                f"<span>{match.score:g}</span><small>/ 100</small></div></div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div style="text-align:center"><span class="badge" '
                f'style="background:{BADGE_COLORS.get(label, "#E91E8C")}">{label}</span></div>',
                unsafe_allow_html=True,
            )
        with right:
            st.markdown(
                bar("Skills (50%)", match.skills_score)
                + bar("Experience (30%)", match.experience_score)
                + bar("Education (20%)", match.education_score),
                unsafe_allow_html=True,
            )

        tab_report, tab_skills, tab_cv, tab_job = st.tabs(
            ["📄 Report", "🎯 Skills", "👤 CV data (Agent 1)", "💼 Job data (Agent 2)"]
        )
        with tab_report:
            st.markdown(report)
            st.download_button("⬇️ Download the report (.md)", report, file_name="matching_report.md")
        with tab_skills:
            st.markdown("**🟢 Required skills matched**")
            st.markdown(chips(match.matched_skills, "chip-ok"), unsafe_allow_html=True)
            st.markdown("**🟡 Partially matched (found by the RAG)**")
            st.markdown(chips(match.partially_matched_skills, "chip-part"), unsafe_allow_html=True)
            st.markdown("**🔴 Missing required skills**")
            st.markdown(chips(match.missing_skills, "chip-miss"), unsafe_allow_html=True)
            st.markdown("**💗 Nice-to-have matched**")
            st.markdown(chips(match.nice_to_have_matched, "chip-nice"), unsafe_allow_html=True)
        with tab_cv:
            st.json(result["cv_data"].model_dump())
        with tab_job:
            st.json(result["job_data"].model_dump())