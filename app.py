"""Streamlit UI for the Prompt Optimizer Engine."""

import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()  # loads keys from .env automatically

from improver import improve_prompt
from scorer import score_prompt

PROVIDERS = {
    "Anthropic (Claude)": {
        "models": ["claude-opus-4-6", "claude-sonnet-4-6", "claude-haiku-4-5"],
        "env_var": "ANTHROPIC_API_KEY",
        "help": "Get free API key → console.anthropic.com",
        "key_label": "Anthropic API Key",
    },
    "Google Gemini": {
        "models": ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro"],
        "env_var": "GEMINI_API_KEY",
        "help": "Free key (no card) → aistudio.google.com  →  Get API Key",
        "key_label": "Gemini API Key",
    },
    "Groq": {
        "models": ["llama-3.3-70b-versatile", "llama3-70b-8192", "mixtral-8x7b-32768"],
        "env_var": "GROQ_API_KEY",
        "help": "Free key (no card) → console.groq.com  →  API Keys",
        "key_label": "Groq API Key",
    },
}

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Prompt Optimizer",
    page_icon="🪄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("⚙️ Settings")

    provider = st.selectbox(
        "AI Provider",
        options=list(PROVIDERS.keys()),
        help="Gemini & Groq are FREE with no credit card required.",
    )

    cfg = PROVIDERS[provider]

    api_key = os.environ.get(cfg["env_var"], "")

    if not api_key:
        st.warning(f"Set `{cfg['env_var']}` in your `.env` file.")
    else:
        st.success(f"{cfg['key_label']} loaded from .env")

    if provider != "Anthropic (Claude)":
        st.caption(f"🆓 {cfg['help']}")

    model = st.selectbox(
        "Model",
        options=cfg["models"],
        help="First option is recommended.",
    )

    st.divider()
    st.markdown(
        """
**How it works**
1. Paste your rough prompt
2. Click **Improve Prompt**
3. Compare before vs after
4. Review quality scores

**Score dimensions**
- 🎯 **Clarity** — how unambiguous the prompt is
- 🔬 **Specificity** — level of concrete detail
- ✅ **Completeness** — role, context & output format
        """
    )

# ── Header ────────────────────────────────────────────────────────────────────
st.title("🪄 Prompt Optimizer Engine")
st.markdown(
    "Turn a vague prompt into a structured, high-quality one — powered by Claude."
)
st.divider()

# ── Input area ────────────────────────────────────────────────────────────────
raw_prompt = st.text_area(
    "Your Raw Prompt",
    height=160,
    placeholder=(
        "e.g.  write something about python\n"
        "      explain machine learning\n"
        "      help me with my resume"
    ),
)

run = st.button("✨ Improve Prompt", type="primary")

# ── Main logic ────────────────────────────────────────────────────────────────
if run:
    if not raw_prompt.strip():
        st.warning("Please enter a prompt before clicking Improve.")
    elif not api_key:
        st.error(f"{cfg['key_label']} is required. Add it in the sidebar.")
    else:
        spinner_msg = {
            "Anthropic (Claude)": "Claude is rewriting your prompt…",
            "Google Gemini": "Gemini is rewriting your prompt…",
            "Groq": "Groq is rewriting your prompt…",
        }[provider]
        with st.spinner(spinner_msg):
            try:
                improved = improve_prompt(
                    raw_prompt=raw_prompt.strip(),
                    api_key=api_key,
                    model=model,
                    provider=provider,
                )
                before_score = score_prompt(raw_prompt)
                after_score = score_prompt(improved)
            except Exception as exc:
                st.error(f"API error: {exc}")
                st.stop()

        st.success("Done! Scroll down to see the results.")
        st.divider()

        # ── Before / After ────────────────────────────────────────────────────
        st.subheader("📝 Before vs After")
        left, right = st.columns(2, gap="large")

        with left:
            st.markdown("#### Original Prompt")
            st.markdown(
                f"""<div style="
                    background:#fff8e7;
                    border-left:4px solid #f0a500;
                    padding:12px 16px;
                    border-radius:6px;
                    font-size:0.95rem;
                    white-space:pre-wrap;
                ">{raw_prompt.strip()}</div>""",
                unsafe_allow_html=True,
            )

        with right:
            st.markdown("#### Improved Prompt")
            st.markdown(improved)
            st.download_button(
                label="⬇️ Download improved prompt",
                data=improved,
                file_name="improved_prompt.md",
                mime="text/markdown",
            )

        st.divider()

        # ── Score comparison ──────────────────────────────────────────────────
        st.subheader("📊 Quality Score Comparison")

        def score_delta(before: float, after: float) -> str:
            diff = after - before
            if diff > 0:
                return f"▲ +{diff:.1f}"
            elif diff < 0:
                return f"▼ {diff:.1f}"
            return "→ 0"

        metric_col1, metric_col2, metric_col3 = st.columns(3)
        metric_col1.metric(
            "Overall",
            f"{after_score.overall}/100  (Grade {after_score.grade})",
            delta=score_delta(before_score.overall, after_score.overall),
        )
        metric_col2.metric(
            "Clarity",
            f"{after_score.clarity}/100",
            delta=score_delta(before_score.clarity, after_score.clarity),
        )
        metric_col3.metric(
            "Specificity",
            f"{after_score.specificity}/100",
            delta=score_delta(before_score.specificity, after_score.specificity),
        )

        # Detailed bars
        score_left, score_right = st.columns(2, gap="large")

        def render_score_card(score, label: str):
            st.markdown(f"**{label}** — Grade **{score.grade}** ({score.overall}/100)")
            st.progress(score.clarity / 100, text=f"Clarity  {score.clarity}/100")
            st.progress(score.specificity / 100, text=f"Specificity  {score.specificity}/100")
            st.progress(score.completeness / 100, text=f"Completeness  {score.completeness}/100")

        with score_left:
            render_score_card(before_score, "Before")
        with score_right:
            render_score_card(after_score, "After")

        # ── Feedback on original ──────────────────────────────────────────────
        if before_score.feedback:
            st.divider()
            st.subheader("💡 Issues Found in the Original Prompt")
            for tip in before_score.feedback:
                st.markdown(f"- {tip}")
