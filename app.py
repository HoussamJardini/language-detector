import streamlit as st
import joblib
import re

# Config page
st.set_page_config(
    page_title="LangDetect AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personnalisé
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 100%);
}

.main-header {
    text-align: center;
    padding: 40px 0;
}

.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #ec4899 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}

.main-subtitle {
    color: #a0a0b0;
    font-size: 1.2rem;
    font-weight: 400;
}

.result-card {
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(236, 72, 153, 0.1) 100%);
    border: 2px solid rgba(102, 126, 234, 0.5);
    border-radius: 20px;
    padding: 40px;
    text-align: center;
    margin: 20px 0;
}

.result-flag {
    font-size: 80px;
    margin-bottom: 15px;
}

.result-language {
    font-size: 2.5rem;
    font-weight: 700;
    color: white;
    margin-bottom: 10px;
}

.result-code {
    display: inline-block;
    background: rgba(255, 255, 255, 0.1);
    padding: 8px 20px;
    border-radius: 20px;
    color: #a0a0b0;
    font-weight: 600;
    letter-spacing: 2px;
}

.prob-container {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 15px;
    padding: 20px;
    margin-top: 20px;
}

.prob-item {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 12px 15px;
    background: rgba(255, 255, 255, 0.05);
    border-radius: 10px;
    margin-bottom: 10px;
}

.prob-bar {
    height: 8px;
    border-radius: 4px;
    transition: width 0.5s ease;
}

.lang-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(110px, 1fr));
    gap: 10px;
    margin-top: 20px;
}

.lang-chip {
    display: flex;
    align-items: center;
    gap: 8px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    padding: 10px 12px;
    transition: all 0.3s ease;
}

.lang-chip:hover {
    background: rgba(102, 126, 234, 0.2);
    border-color: rgba(102, 126, 234, 0.5);
}

.stTextArea textarea {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 2px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 15px !important;
    color: white !important;
    font-size: 16px !important;
}

.stTextArea textarea:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.3) !important;
}

.stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 2px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 15px 30px !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 40px rgba(102, 126, 234, 0.4) !important;
}

.example-btn {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 8px 16px;
    color: #a0a0b0;
    cursor: pointer;
    transition: all 0.3s ease;
}

.footer {
    text-align: center;
    padding: 40px 0;
    color: #a0a0b0;
    font-size: 14px;
}

div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# Charger les modèles (avec cache)
@st.cache_resource
def load_models():
    tfidf = joblib.load('models/tfidf_vectorizer.pkl')
    label_encoder = joblib.load('models/label_encoder.pkl')
    models = {
        'SVM (Rapide & Précis)': joblib.load('models/svm_model.pkl'),
        'Logistic Regression': joblib.load('models/logistic_regression_model.pkl'),
        'Naive Bayes': joblib.load('models/naive_bayes_model.pkl')
    }
    return tfidf, label_encoder, models

tfidf, label_encoder, models = load_models()

# Infos langues
language_info = {
    'ara': {'name': 'Arabic', 'flag': '🇸🇦', 'color': '#1abc9c'},
    'ben': {'name': 'Bengali', 'flag': '🇧🇩', 'color': '#2ecc71'},
    'deu': {'name': 'German', 'flag': '🇩🇪', 'color': '#3498db'},
    'eng': {'name': 'English', 'flag': '🇬🇧', 'color': '#9b59b6'},
    'fra': {'name': 'French', 'flag': '🇫🇷', 'color': '#e74c3c'},
    'guj': {'name': 'Gujarati', 'flag': '🇮🇳', 'color': '#f39c12'},
    'hin': {'name': 'Hindi', 'flag': '🇮🇳', 'color': '#e67e22'},
    'ind': {'name': 'Indonesian', 'flag': '🇮🇩', 'color': '#1abc9c'},
    'ita': {'name': 'Italian', 'flag': '🇮🇹', 'color': '#2ecc71'},
    'jav': {'name': 'Javanese', 'flag': '🇮🇩', 'color': '#3498db'},
    'jpn': {'name': 'Japanese', 'flag': '🇯🇵', 'color': '#9b59b6'},
    'kor': {'name': 'Korean', 'flag': '🇰🇷', 'color': '#e74c3c'},
    'mar': {'name': 'Marathi', 'flag': '🇮🇳', 'color': '#f39c12'},
    'nld': {'name': 'Dutch', 'flag': '🇳🇱', 'color': '#e67e22'},
    'pan': {'name': 'Punjabi', 'flag': '🇮🇳', 'color': '#1abc9c'},
    'pol': {'name': 'Polish', 'flag': '🇵🇱', 'color': '#2ecc71'},
    'por': {'name': 'Portuguese', 'flag': '🇵🇹', 'color': '#3498db'},
    'ron': {'name': 'Romanian', 'flag': '🇷🇴', 'color': '#9b59b6'},
    'rus': {'name': 'Russian', 'flag': '🇷🇺', 'color': '#e74c3c'},
    'spa': {'name': 'Spanish', 'flag': '🇪🇸', 'color': '#f39c12'},
    'tam': {'name': 'Tamil', 'flag': '🇮🇳', 'color': '#e67e22'},
    'tel': {'name': 'Telugu', 'flag': '🇮🇳', 'color': '#1abc9c'},
    'tha': {'name': 'Thai', 'flag': '🇹🇭', 'color': '#2ecc71'},
    'tur': {'name': 'Turkish', 'flag': '🇹🇷', 'color': '#3498db'},
    'ukr': {'name': 'Ukrainian', 'flag': '🇺🇦', 'color': '#9b59b6'},
    'urd': {'name': 'Urdu', 'flag': '🇵🇰', 'color': '#e74c3c'},
    'vie': {'name': 'Vietnamese', 'flag': '🇻🇳', 'color': '#f39c12'},
    'zho': {'name': 'Chinese', 'flag': '🇨🇳', 'color': '#e67e22'}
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
    
    info = language_info.get(code, {'name': code, 'flag': '🌍', 'color': '#95a5a6'})
    
    probabilities = []
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(text_vectorized)[0]
        top_5_idx = proba.argsort()[-5:][::-1]
        
        for idx in top_5_idx:
            lang_code = label_encoder.classes_[idx]
            lang_info = language_info.get(lang_code, {'name': lang_code, 'flag': '🌍', 'color': '#95a5a6'})
            probabilities.append({
                'code': lang_code,
                'name': lang_info['name'],
                'flag': lang_info['flag'],
                'color': lang_info['color'],
                'confidence': proba[idx] * 100
            })
    
    return code, info, probabilities

# Header
st.markdown("""
<div class="main-header">
    <div class="main-title">🌍 LangDetect AI</div>
    <div class="main-subtitle">Detect 28 languages instantly with Machine Learning</div>
</div>
""", unsafe_allow_html=True)

# Layout
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    # Input
    text = st.text_area(
        "✍️ Enter your text",
        placeholder="Type or paste text in any language...",
        height=200,
        key="text_input"
    )
    
    # Model selection
    model_name = st.selectbox(
        "🤖 Select Model",
        list(models.keys()),
        index=0
    )
    
    # Detect button
    detect_clicked = st.button("🔍 Detect Language", use_container_width=True)
    
    # Examples
    st.markdown("#### 💡 Try these examples:")
    examples = {
        "English": "The quick brown fox jumps over the lazy dog. This is a common sentence.",
        "French": "Bonjour à tous! La France est un magnifique pays avec une riche culture.",
        "Arabic": "مرحبا بكم في تطبيق كشف اللغات. هذا النص مكتوب باللغة العربية",
        "Spanish": "Hola amigos! España es un país maravilloso con playas hermosas.",
        "Chinese": "这是一个中文测试句子。中国有着悠久的历史和灿烂的文化。",
        "Japanese": "日本は美しい国です。桜の花が春に咲きます。"
    }
    
    cols = st.columns(3)
    for i, (lang, example_text) in enumerate(examples.items()):
        with cols[i % 3]:
            if st.button(lang, key=f"example_{lang}", use_container_width=True):
                st.session_state.text_input = example_text
                st.rerun()

with col2:
    if detect_clicked and text.strip():
        code, info, probabilities = detect_language(text, model_name)
        
        # Result card
        st.markdown(f"""
        <div class="result-card">
            <div class="result-flag">{info['flag']}</div>
            <div class="result-language">{info['name']}</div>
            <div class="result-code">{code.upper()}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Probabilities
        if probabilities:
            st.markdown("#### 📊 Confidence Scores")
            for i, prob in enumerate(probabilities):
                col_a, col_b, col_c = st.columns([1, 4, 1])
                with col_a:
                    st.markdown(f"**{prob['flag']}**")
                with col_b:
                    st.progress(prob['confidence'] / 100)
                with col_c:
                    st.markdown(f"**{prob['confidence']:.1f}%**")
    
    elif detect_clicked:
        st.warning("⚠️ Please enter some text first!")
    
    else:
        st.markdown("""
        <div style="
            text-align: center;
            padding: 80px 20px;
            color: #a0a0b0;
            background: rgba(255,255,255,0.02);
            border: 2px dashed rgba(255,255,255,0.1);
            border-radius: 20px;
        ">
            <div style="font-size: 48px; margin-bottom: 15px;">✨</div>
            <div>Enter text and click detect to see results</div>
        </div>
        """, unsafe_allow_html=True)

# Supported Languages
with st.expander("🌐 28 Supported Languages"):
    lang_cols = st.columns(7)
    for i, (code, info) in enumerate(language_info.items()):
        with lang_cols[i % 7]:
            st.markdown(f"{info['flag']} {info['name']}")

# Footer
st.markdown("""
<div class="footer">
    Built with exhaustion using Streamlit • 28 Languages • 3 ML Models
</div>
""", unsafe_allow_html=True)