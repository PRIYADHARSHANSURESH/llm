import streamlit as st
from summarizer import extractive_summary, get_stats

st.set_page_config(
    page_title="NLP Text Summarizer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background: #0a0a0f;
    color: #e8e8f0;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem; max-width: 1200px; }

/* Hero */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    background: radial-gradient(ellipse 80% 60% at 50% -20%, rgba(99,102,241,0.15) 0%, transparent 70%);
}
.hero-badge {
    display: inline-block;
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.4);
    color: #a5b4fc;
    padding: 4px 14px;
    border-radius: 999px;
    font-size: 0.75rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-weight: 600;
    margin-bottom: 1rem;
}
.hero h1 {
    font-size: clamp(2rem, 5vw, 3.5rem);
    font-weight: 700;
    background: linear-gradient(135deg, #e8e8f0 0%, #a5b4fc 50%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.75rem;
    line-height: 1.1;
}
.hero p {
    color: #9090a8;
    font-size: 1.05rem;
    max-width: 560px;
    margin: 0 auto;
    line-height: 1.7;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: rgba(99,102,241,0.3); }

/* Stat cards */
.stats-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.75rem;
    margin: 1rem 0;
}
.stat-card {
    background: rgba(99,102,241,0.06);
    border: 1px solid rgba(99,102,241,0.18);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.stat-val {
    font-size: 1.8rem;
    font-weight: 700;
    color: #a5b4fc;
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
}
.stat-label {
    font-size: 0.72rem;
    color: #6060a0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 4px;
}

/* Summary output */
.summary-box {
    background: linear-gradient(135deg, rgba(99,102,241,0.08), rgba(129,140,248,0.04));
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 16px;
    padding: 1.75rem;
    line-height: 1.85;
    font-size: 1rem;
    color: #d0d0e8;
    position: relative;
    overflow-wrap: break-word;
    white-space: pre-wrap;
}
.summary-box::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #6366f1, #a5b4fc, #6366f1);
}

/* Pipeline steps */
.pipeline {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin: 1rem 0;
}
.step {
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 8px;
    padding: 6px 14px;
    font-size: 0.8rem;
    color: #a5b4fc;
    font-weight: 500;
}
.arrow { color: #3f3f6e; font-size: 1rem; }

/* Section labels */
.section-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #5050a0;
    font-weight: 600;
    margin-bottom: 0.5rem;
}

/* Compression bar */
.bar-wrap {
    background: rgba(255,255,255,0.05);
    border-radius: 999px;
    height: 6px;
    overflow: hidden;
    margin-top: 6px;
}
.bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #6366f1, #a5b4fc);
    transition: width 0.6s ease;
}

/* Buttons - override Streamlit */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #818cf8) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.02em !important;
    transition: opacity 0.2s !important;
    width: 100%;
}
.stButton > button:hover { opacity: 0.85 !important; }

/* Textarea */
.stTextArea textarea {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    color: #e8e8f0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.95rem !important;
}
.stTextArea textarea:focus {
    border-color: rgba(99,102,241,0.5) !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.1) !important;
}

/* Slider */
.stSlider [data-baseweb="slider"] { padding: 0 !important; }

/* Divider */
hr { border-color: rgba(255,255,255,0.06) !important; }
</style>
""", unsafe_allow_html=True)


# ── Hero ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">🧠 NLP · Extractive Summarization</div>
  <h1>Text Summarizer</h1>
  <p>Paste any long-form text and get a precise, meaningful summary using NLP frequency analysis — no AI API needed.</p>
</div>
""", unsafe_allow_html=True)

# ── Pipeline visual ─────────────────────────────────────────────────────────
st.markdown("""
<div class="pipeline">
  <div class="step">📥 Input Text</div><div class="arrow">→</div>
  <div class="step">🧹 Cleaning</div><div class="arrow">→</div>
  <div class="step">✂️ Tokenization</div><div class="arrow">→</div>
  <div class="step">🚫 Stopword Removal</div><div class="arrow">→</div>
  <div class="step">📊 Frequency Scoring</div><div class="arrow">→</div>
  <div class="step">🏆 Sentence Ranking</div><div class="arrow">→</div>
  <div class="step">📝 Summary</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ── Main layout ──────────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown('<div class="section-label">Input</div>', unsafe_allow_html=True)

    # Sample texts
    samples = {
        "None": "",
        "Artificial Intelligence": """Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural intelligence displayed by animals including humans. AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes actions that maximize its chance of achieving its goals. The term "artificial intelligence" had previously been used to describe machines that mimic and display human cognitive skills associated with the human mind, such as learning and problem-solving. This definition has since been rejected by major AI researchers who now describe AI in terms of rationality and acting rationally, which does not limit how intelligence can be articulated. AI applications include advanced web search engines, recommendation systems, understanding human speech, self-driving cars, automated decision-making and competing at the highest level in strategic game systems. As machines become increasingly capable, tasks considered to require intelligence are often removed from the definition of AI, a phenomenon known as the AI effect. Artificial intelligence was founded as an academic discipline in 1956, and in the years since it has experienced several waves of optimism, followed by disappointment and the loss of funding, followed by new approaches, success and renewed funding. AI research has tried and discarded many different approaches, including simulating the brain, modeling human problem solving, formal logic, large databases of knowledge, and imitating animal behavior. In the first decades of the 21st century, highly mathematical and statistical machine learning has dominated the field, and this technique has proved highly successful, helping to solve many challenging problems throughout industry and academia.""",
        "Climate Change": """Climate change refers to long-term shifts in temperatures and weather patterns. These shifts may be natural, such as through variations in the solar cycle. But since the 1800s, human activities have been the main driver of climate change, primarily due to burning fossil fuels like coal, oil and gas. Burning fossil fuels generates greenhouse gas emissions that act like a blanket wrapped around the Earth, trapping the sun's heat and raising temperatures. Examples of greenhouse gas emissions that are causing climate change include carbon dioxide and methane. These come from using gasoline for driving a car or coal for heating a building, for example. Clearing land and forests can also release carbon dioxide. Landfills for garbage are a major source of methane emissions. Energy, food and land use, and industry are among the biggest emitters. The consequences of climate change now include, among others, intense droughts, water scarcity, severe fires, rising sea levels, flooding, melting polar ice, catastrophic storms and declining biodiversity. Climate action requires urgent, transformative change. It is a global challenge and requires international cooperation to address it at scale."""
    }

    sample_choice = st.selectbox("Try a sample text", list(samples.keys()), label_visibility="collapsed")

    default_text = samples[sample_choice]
    user_text = st.text_area(
        "Paste your text here...",
        value=default_text,
        height=280,
        placeholder="Paste any article, essay, or document here...",
        label_visibility="collapsed"
    )

    num_sentences = st.slider("Summary length (sentences)", min_value=1, max_value=10, value=3)

    summarize_btn = st.button("✨ Summarize", use_container_width=True)


with col_right:
    st.markdown('<div class="section-label">Output</div>', unsafe_allow_html=True)

    if summarize_btn and user_text.strip():
        with st.spinner("Processing..."):
            summary, scored = extractive_summary(user_text, num_sentences)
            stats = get_stats(user_text, summary)

        # Stats row
        compression = round((1 - stats["summary_words"] / stats["input_words"]) * 100) if stats["input_words"] else 0
        st.markdown(f"""
        <div class="stats-row">
          <div class="stat-card">
            <div class="stat-val">{stats["input_words"]}</div>
            <div class="stat-label">Input Words</div>
          </div>
          <div class="stat-card">
            <div class="stat-val">{stats["summary_words"]}</div>
            <div class="stat-label">Summary Words</div>
          </div>
          <div class="stat-card">
            <div class="stat-val">{stats["input_sents"]}</div>
            <div class="stat-label">Input Sentences</div>
          </div>
          <div class="stat-card">
            <div class="stat-val">{compression}%</div>
            <div class="stat-label">Compressed</div>
          </div>
        </div>
        <div style="margin: 0.5rem 0 1rem;">
          <div class="section-label">Compression ratio</div>
          <div class="bar-wrap">
            <div class="bar-fill" style="width:{compression}%"></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-label">Generated Summary</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="summary-box">{summary}</div>', unsafe_allow_html=True)

        # Copy button
        st.text_area("Copy summary", value=summary, height=100, label_visibility="collapsed", key="copy_box")

        # Top scored sentences breakdown
        with st.expander("🔍 Sentence scores (top ranked)"):
            for i, (sent, score) in enumerate(scored[:6], 1):
                bar_w = int(score * 100)
                st.markdown(f"""
                <div style="margin-bottom:0.75rem;">
                  <div style="display:flex;justify-content:space-between;margin-bottom:3px;">
                    <span style="font-size:0.8rem;color:#9090a8;">#{i}</span>
                    <span style="font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:#a5b4fc;">{score:.4f}</span>
                  </div>
                  <div class="bar-wrap"><div class="bar-fill" style="width:{bar_w}%"></div></div>
                  <div style="font-size:0.85rem;color:#b0b0c8;margin-top:4px;">{sent[:120]}{'...' if len(sent)>120 else ''}</div>
                </div>
                """, unsafe_allow_html=True)

    elif summarize_btn and not user_text.strip():
        st.warning("Please enter some text first.")
    else:
        st.markdown("""
        <div class="card" style="text-align:center;padding:3rem 2rem;color:#5050a0;">
          <div style="font-size:3rem;margin-bottom:1rem;">📄</div>
          <div style="font-size:1rem;font-weight:500;color:#7070a0;">Your summary will appear here</div>
          <div style="font-size:0.85rem;margin-top:0.5rem;">Paste text on the left and click Summarize</div>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center;color:#3f3f6e;font-size:0.8rem;padding:1rem 0;">
  NLP Text Summarizer · Built with Python, NLTK &amp; Streamlit · PRIYADHARSHAN S · K.S. Rangasamy College of Technology
</div>
""", unsafe_allow_html=True)
