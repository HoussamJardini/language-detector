from http.server import BaseHTTPRequestHandler
import json
import joblib
import re
import os

# Chemin des modèles
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')

# Charger les modèles
tfidf = joblib.load(os.path.join(MODEL_DIR, 'tfidf_vectorizer.pkl'))
label_encoder = joblib.load(os.path.join(MODEL_DIR, 'label_encoder.pkl'))
models = {
    'naive_bayes': joblib.load(os.path.join(MODEL_DIR, 'naive_bayes_model.pkl')),
    'svm': joblib.load(os.path.join(MODEL_DIR, 'svm_model.pkl')),
    'logistic_regression': joblib.load(os.path.join(MODEL_DIR, 'logistic_regression_model.pkl'))
}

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

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))
        
        text = data.get('text', '')
        model_name = data.get('model', 'naive_bayes')
        
        if not text.strip():
            self.send_response(400)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': 'No text provided'}).encode())
            return
        
        # Prétraitement et prédiction
        text_clean = preprocess_text(text)
        text_vectorized = tfidf.transform([text_clean])
        
        model = models.get(model_name, models['naive_bayes'])
        prediction = model.predict(text_vectorized)[0]
        code = label_encoder.inverse_transform([prediction])[0]
        
        info = language_info.get(code, {'name': code, 'flag': '🌍'})
        
        result = {
            'code': code,
            'name': info['name'],
            'flag': info['flag'],
            'probabilities': []
        }
        
        # Probabilités
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(text_vectorized)[0]
            top_5_idx = proba.argsort()[-5:][::-1]
            
            for idx in top_5_idx:
                lang_code = label_encoder.classes_[idx]
                lang_info = language_info.get(lang_code, {'name': lang_code, 'flag': '🌍'})
                result['probabilities'].append({
                    'code': lang_code,
                    'name': lang_info['name'],
                    'flag': lang_info['flag'],
                    'confidence': round(float(proba[idx]) * 100, 2)
                })
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()