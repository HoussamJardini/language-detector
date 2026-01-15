import streamlit as st
import joblib
import re

# Config page
st.set_page_config(
    page_title="LangDetect",
    page_icon="🌐",  # Utilise un emoji standard au lieu de ◎
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialiser session state
if 'example_text' not in st.session_state:
    st.session_state.example_text = ""

# CSS Pro - Clean & Modern
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg-primary: #09090b;
    --bg-secondary: #18181b;
    --bg-card: #1c1c21;
    --bg-hover: #27272a;
    --border: #27272a;
    --border-light: #3f3f46;
    --text-primary: #fafafa;
    --text-secondary: #a1a1aa;
    --text-muted: #71717a;
    --accent: #3b82f6;
    --accent-light: #60a5fa;
    --success: #22c55e;
    --gradient-1: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
    --gradient-2: linear-gradient(135deg, #06b6d4 0%, #3b82f6 100%);
}

* {
    font-family: 'Space Grotesk', sans-serif !important;
}

code, .mono {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Hide Streamlit Elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stDeployButton {display: none;}

/* Main App */
.stApp {
    background: var(--bg-primary);
}

[data-testid="stAppViewContainer"] {
    background: var(--bg-primary);
}

[data-testid="stHeader"] {
    background: transparent;
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: var(--bg-primary);
}

::-webkit-scrollbar-thumb {
    background: var(--border);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: var(--border-light);
}

/* Navigation Bar */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 60px;
}

.nav-logo {
    display: flex;
    align-items: center;
    gap: 12px;
}

.nav-logo-icon {
    width: 40px;
    height: 40px;
    background: var(--gradient-1);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    color: white;
}

.nav-logo-text {
    font-size: 20px;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: -0.5px;
}

.nav-badge {
    background: var(--bg-hover);
    border: 1px solid var(--border);
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    color: var(--text-secondary);
    font-weight: 500;
}

/* Hero Section */
.hero {
    text-align: center;
    max-width: 700px;
    margin: 0 auto 60px;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(59, 130, 246, 0.1);
    border: 1px solid rgba(59, 130, 246, 0.2);
    padding: 8px 16px;
    border-radius: 50px;
    font-size: 13px;
    color: var(--accent-light);
    margin-bottom: 24px;
    font-weight: 500;
}

.hero-badge-dot {
    width: 6px;
    height: 6px;
    background: var(--success);
    border-radius: 50%;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

.hero-title {
    font-size: 56px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.1;
    letter-spacing: -2px;
    margin-bottom: 20px;
}

.hero-title-gradient {
    background: var(--gradient-1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 18px;
    color: var(--text-secondary);
    line-height: 1.6;
    font-weight: 400;
}

/* Main Card */
.main-card {
    background: var(--bg-secondary);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 32px;
    margin-bottom: 24px;
}

.card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 24px;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
}

.card-title {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-primary);
    text-transform: uppercase;
    letter-spacing: 1px;
}

.card-subtitle {
    font-size: 13px;
    color: var(--text-muted);
}

/* Text Area */
.stTextArea textarea {
    background: var(--bg-primary) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-primary) !important;
    font-size: 15px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    padding: 16px !important;
    line-height: 1.6 !important;
    transition: all 0.2s ease !important;
}

.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15) !important;
}

.stTextArea textarea::placeholder {
    color: var(--text-muted) !important;
}

.stTextArea label {
    display: none !important;
}

/* Select Box */
.stSelectbox > div > div {
    background: var(--bg-primary) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    font-size: 14px !important;
}

.stSelectbox label {
    color: var(--text-secondary) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    margin-bottom: 8px !important;
}

/* Buttons */
.stButton > button {
    background: var(--gradient-1) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 14px 28px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.2px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.25) !important;
}

.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(59, 130, 246, 0.35) !important;
}

.stButton > button:active {
    transform: translateY(0) !important;
}

/* Example Chips */
.examples-container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 16px;
}

.example-chip {
    background: var(--bg-primary);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 16px;
    font-size: 13px;
    color: var(--text-secondary);
    cursor: pointer;
    transition: all 0.2s ease;
    font-weight: 500;
}

.example-chip:hover {
    border-color: var(--accent);
    color: var(--text-primary);
    background: rgba(59, 130, 246, 0.05);
}

/* Result Card */
.result-container {
    background: var(--bg-secondary);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
}

.result-header {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
    border-bottom: 1px solid var(--border);
    padding: 48px 32px;
    text-align: center;
}

.result-flag {
    font-size: 72px;
    margin-bottom: 16px;
    display: block;
}

.result-language {
    font-size: 32px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -1px;
    margin-bottom: 8px;
}

.result-code {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--bg-primary);
    border: 1px solid var(--border);
    padding: 8px 16px;
    border-radius: 8px;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 13px;
    color: var(--text-secondary);
    font-weight: 500;
}

.result-code-dot {
    width: 8px;
    height: 8px;
    background: var(--success);
    border-radius: 50%;
}

.result-body {
    padding: 24px 32px;
}

.prob-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 20px;
}

.prob-title {
    font-size: 13px;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.prob-item {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 14px 16px;
    background: var(--bg-primary);
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-bottom: 10px;
    transition: all 0.2s ease;
}

.prob-item:hover {
    border-color: var(--border-light);
}

.prob-rank {
    font-size: 12px;
    font-weight: 600;
    color: var(--text-muted);
    min-width: 24px;
    font-family: 'JetBrains Mono', monospace !important;
}

.prob-flag {
    font-size: 24px;
}

.prob-info {
    flex: 1;
}

.prob-name {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 6px;
}

.prob-bar-bg {
    height: 4px;
    background: var(--bg-hover);
    border-radius: 2px;
    overflow: hidden;
}

.prob-bar {
    height: 100%;
    background: var(--gradient-1);
    border-radius: 2px;
    transition: width 0.5s ease;
}

.prob-value {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-primary);
    min-width: 50px;
    text-align: right;
    font-family: 'JetBrains Mono', monospace !important;
}

/* Empty State */
.empty-state {
    text-align: center;
    padding: 80px 40px;
    background: var(--bg-secondary);
    border: 1px dashed var(--border);
    border-radius: 16px;
}

.empty-icon {
    width: 64px;
    height: 64px;
    background: var(--bg-hover);
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 20px;
    font-size: 28px;
}

.empty-title {
    font-size: 16px;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 8px;
}

.empty-subtitle {
    font-size: 14px;
    color: var(--text-muted);
}

/* Languages Grid */
.languages-section {
    margin-top: 60px;
    padding-top: 40px;
    border-top: 1px solid var(--border);
}

.languages-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 24px;
}

.languages-title {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 1px;
}

.languages-count {
    font-size: 13px;
    color: var(--text-muted);
}

.lang-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: 8px;
}

.lang-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 14px;
    background: var(--bg-secondary);
    border: 1px solid var(--border);
    border-radius: 10px;
    transition: all 0.2s ease;
}

.lang-item:hover {
    border-color: var(--border-light);
    background: var(--bg-hover);
}

.lang-flag {
    font-size: 18px;
}

.lang-name {
    font-size: 13px;
    color: var(--text-secondary);
    font-weight: 500;
}

/* Footer */
.footer {
    margin-top: 80px;
    padding: 32px 0;
    border-top: 1px solid var(--border);
    text-align: center;
}

.footer-text {
    font-size: 13px;
    color: var(--text-muted);
}

.footer-link {
    color: var(--text-secondary);
    text-decoration: none;
    transition: color 0.2s ease;
}

.footer-link:hover {
    color: var(--accent);
}

/* Streamlit Overrides */
.stProgress > div > div {
    background: var(--bg-hover) !important;
    border-radius: 4px !important;
}

.stProgress > div > div > div {
    background: var(--gradient-1) !important;
    border-radius: 4px !important;
}

div[data-testid="stExpander"] {
    background: transparent !important;
    border: none !important;
}

div[data-testid="stExpander"] details {
    background: var(--bg-secondary) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] summary {
    color: var(--text-primary) !important;
    font-weight: 500 !important;
}

.stAlert {
    background: rgba(234, 179, 8, 0.1) !important;
    border: 1px solid rgba(234, 179, 8, 0.2) !important;
    border-radius: 10px !important;
    color: #fbbf24 !important;
}

/* Column gaps */
[data-testid="column"] {
    padding: 0 16px;
}

/* Remove default padding */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1200px !important;
}
</style>
""", unsafe_allow_html=True)

# Charger les modèles
@st.cache_resource
def load_models():
    tfidf = joblib.load('models/tfidf_vectorizer.pkl')
    label_encoder = joblib.load('models/label_encoder.pkl')
    models = {
        'Naive Bayes': joblib.load('models/naive_bayes_model.pkl'),
        'SVM': joblib.load('models/svm_model.pkl'),
        'Logistic Regression': joblib.load('models/logistic_regression_model.pkl')
    }
    return tfidf, label_encoder, models

tfidf, label_encoder, models = load_models()

# Infos langues
language_info = {
    'ara': {'name': 'Arabic', 'flag': '🇸🇦'},
    'ben': {'name': 'Bengali', 'flag': '🇧🇩'},
    'deu': {'name': 'German', 'flag': '🇩🇪'},
    'eng': {'name': 'English', 'flag': '🇬🇧'},
    'fra': {'name': 'French', 'flag': '🇫🇷'},
    'guj': {'name': 'Gujarati', 'flag': '🇮🇳'},
    'hin': {'name': 'Hindi', 'flag': '🇮🇳'},
    'ind': {'name': 'Indonesian', 'flag': '🇮🇩'},
    'ita': {'name': 'Italian', 'flag': '🇮🇹'},
    'jav': {'name': 'Javanese', 'flag': '🇮🇩'},
    'jpn': {'name': 'Japanese', 'flag': '🇯🇵'},
    'kor': {'name': 'Korean', 'flag': '🇰🇷'},
    'mar': {'name': 'Marathi', 'flag': '🇮🇳'},
    'nld': {'name': 'Dutch', 'flag': '🇳🇱'},
    'pan': {'name': 'Punjabi', 'flag': '🇮🇳'},
    'pol': {'name': 'Polish', 'flag': '🇵🇱'},
    'por': {'name': 'Portuguese', 'flag': '🇵🇹'},
    'ron': {'name': 'Romanian', 'flag': '🇷🇴'},
    'rus': {'name': 'Russian', 'flag': '🇷🇺'},
    'spa': {'name': 'Spanish', 'flag': '🇪🇸'},
    'tam': {'name': 'Tamil', 'flag': '🇮🇳'},
    'tel': {'name': 'Telugu', 'flag': '🇮🇳'},
    'tha': {'name': 'Thai', 'flag': '🇹🇭'},
    'tur': {'name': 'Turkish', 'flag': '🇹🇷'},
    'ukr': {'name': 'Ukrainian', 'flag': '🇺🇦'},
    'urd': {'name': 'Urdu', 'flag': '🇵🇰'},
    'vie': {'name': 'Vietnamese', 'flag': '🇻🇳'},
    'zho': {'name': 'Chinese', 'flag': '🇨🇳'}
}

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\d+', '', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def detect_language(text, model_name):
    text_clean = preprocess_text(text)
    text_vectorized = tfidf.transform([text_clean])
    
    model = models[model_name]
    prediction = model.predict(text_vectorized)[0]
    code = label_encoder.inverse_transform([prediction])[0]
    
    info = language_info.get(code, {'name': code, 'flag': '🌍'})
    
    probabilities = []
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(text_vectorized)[0]
        top_5_idx = proba.argsort()[-5:][::-1]
        
        for idx in top_5_idx:
            lang_code = label_encoder.classes_[idx]
            lang_info = language_info.get(lang_code, {'name': lang_code, 'flag': '🌍'})
            probabilities.append({
                'code': lang_code,
                'name': lang_info['name'],
                'flag': lang_info['flag'],
                'confidence': proba[idx] * 100
            })
    
    return code, info, probabilities

# Examples
examples = {
    "English": "The quick brown fox jumps over the lazy dog. This is a common sentence used in typography.",
    "French": "Bonjour à tous! La France est un magnifique pays avec une riche histoire et culture.",
    "Arabic": "مرحبا بكم في تطبيق كشف اللغات. هذا النص مكتوب باللغة العربية الفصحى",
    "Spanish": "Hola amigos! España es un país maravilloso con playas hermosas y comida deliciosa.",
    "Chinese": "这是一个中文测试句子。中国有着悠久的历史和灿烂的文化传统。",
    "Japanese": "日本は美しい国です。桜の花が春に咲きます。富士山は日本の象徴です。"
}

# Navigation

st.markdown("""
<div class="navbar">
    <div class="nav-logo">
        <div class="nav-logo-icon">🌐</div>
        <span class="nav-logo-text">LangDetect</span>
    </div>
    <div class="nav-badge">v1.0 • 28 Languages</div>
</div>
""", unsafe_allow_html=True)
# Hero Section
st.markdown("""
<div class="hero">
    <div class="hero-badge">
        <span class="hero-badge-dot"></span>
        Machine Learning Powered
    </div>
    <h1 class="hero-title">
        Detect Any <span class="hero-title-gradient">Language</span><br>Instantly
    </h1>
    <p class="hero-subtitle">
        Advanced language detection powered by machine learning. 
        Supports 28 languages with high accuracy and real-time results.
    </p>
</div>
""", unsafe_allow_html=True)

# Main Content
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    # Example buttons
    st.markdown("**Quick Examples**")
    cols = st.columns(3)
    for i, (lang, example_text) in enumerate(examples.items()):
        with cols[i % 3]:
            if st.button(lang, key=f"ex_{lang}", use_container_width=True):
                st.session_state.example_text = example_text

    st.markdown("<div style='height: 16px'></div>", unsafe_allow_html=True)
    
    # Text input
    text = st.text_area(
        "Input",
        value=st.session_state.example_text,
        placeholder="Enter or paste text in any language to detect...",
        height=180,
        label_visibility="collapsed"
    )
    
    st.markdown("<div style='height: 8px'></div>", unsafe_allow_html=True)
    
    # Model & Button
    c1, c2 = st.columns([1, 1])
    with c1:
        model_name = st.selectbox(
            "Model",
            list(models.keys()),
            index=0
        )
    with c2:
        st.markdown("<div style='height: 32px'></div>", unsafe_allow_html=True)
        detect_clicked = st.button("Detect Language →", use_container_width=True, type="primary")

with col2:
    if detect_clicked and text.strip():
        code, info, probabilities = detect_language(text, model_name)
        
        # Result
        st.markdown(f"""
        <div class="result-container">
            <div class="result-header">
                <span class="result-flag">{info['flag']}</span>
                <div class="result-language">{info['name']}</div>
                <div class="result-code">
                    <span class="result-code-dot"></span>
                    {code.upper()}
                </div>
            </div>
            <div class="result-body">
                <div class="prob-header">
                    <span class="prob-title">Confidence Analysis</span>
                </div>
        """, unsafe_allow_html=True)
        
        if probabilities:
            probs_html = ""
            for i, prob in enumerate(probabilities):
                probs_html += f"""
                <div class="prob-item">
                    <span class="prob-rank">{i+1:02d}</span>
                    <span class="prob-flag">{prob['flag']}</span>
                    <div class="prob-info">
                        <div class="prob-name">{prob['name']}</div>
                        <div class="prob-bar-bg">
                            <div class="prob-bar" style="width: {prob['confidence']}%"></div>
                        </div>
                    </div>
                    <span class="prob-value">{prob['confidence']:.1f}%</span>
                </div>
                """
            st.markdown(probs_html + "</div></div>", unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="text-align: center; padding: 20px; color: var(--text-muted);">
                    SVM model doesn't provide probability scores
                </div>
            </div></div>
            """, unsafe_allow_html=True)
    
    elif detect_clicked:
        st.warning("Please enter some text to detect the language.")
    
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-icon">🔍</div>
            <div class="empty-title">Ready to Detect</div>
            <div class="empty-subtitle">Enter text on the left and click detect to analyze</div>
        </div>
        """, unsafe_allow_html=True)

# Supported Languages
st.markdown("""
<div class="languages-section">
    <div class="languages-header">
        <span class="languages-title">Supported Languages</span>
        <span class="languages-count">28 languages available</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Language grid
lang_html = '<div class="lang-grid">'
for code, info in language_info.items():
    lang_html += f"""
    <div class="lang-item">
        <span class="lang-flag">{info['flag']}</span>
        <span class="lang-name">{info['name']}</span>
    </div>
    """
lang_html += '</div>'
st.markdown(lang_html, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <p class="footer-text">
        Built with Machine Learning • 
        <span class="footer-link">Space Grotesk</span> Typography • 
        Streamlit Framework
    </p>
</div>
""", unsafe_allow_html=True)