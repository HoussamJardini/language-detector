import { useState } from 'react'

const languages = {
  ara: { name: 'Arabic', flag: '🇸🇦' },
  ben: { name: 'Bengali', flag: '🇧🇩' },
  deu: { name: 'German', flag: '🇩🇪' },
  eng: { name: 'English', flag: '🇬🇧' },
  fra: { name: 'French', flag: '🇫🇷' },
  guj: { name: 'Gujarati', flag: '🇮🇳' },
  hin: { name: 'Hindi', flag: '🇮🇳' },
  ind: { name: 'Indonesian', flag: '🇮🇩' },
  ita: { name: 'Italian', flag: '🇮🇹' },
  jav: { name: 'Javanese', flag: '🇮🇩' },
  jpn: { name: 'Japanese', flag: '🇯🇵' },
  kor: { name: 'Korean', flag: '🇰🇷' },
  mar: { name: 'Marathi', flag: '🇮🇳' },
  nld: { name: 'Dutch', flag: '🇳🇱' },
  pan: { name: 'Punjabi', flag: '🇮🇳' },
  pol: { name: 'Polish', flag: '🇵🇱' },
  por: { name: 'Portuguese', flag: '🇵🇹' },
  ron: { name: 'Romanian', flag: '🇷🇴' },
  rus: { name: 'Russian', flag: '🇷🇺' },
  spa: { name: 'Spanish', flag: '🇪🇸' },
  tam: { name: 'Tamil', flag: '🇮🇳' },
  tel: { name: 'Telugu', flag: '🇮🇳' },
  tha: { name: 'Thai', flag: '🇹🇭' },
  tur: { name: 'Turkish', flag: '🇹🇷' },
  ukr: { name: 'Ukrainian', flag: '🇺🇦' },
  urd: { name: 'Urdu', flag: '🇵🇰' },
  vie: { name: 'Vietnamese', flag: '🇻🇳' },
  zho: { name: 'Chinese', flag: '🇨🇳' }
}

const examples = [
  { lang: 'English', text: 'The quick brown fox jumps over the lazy dog. This is a common sentence used in typography.' },
  { lang: 'French', text: 'Bonjour à tous! La France est un magnifique pays avec une riche histoire et culture.' },
  { lang: 'Arabic', text: 'مرحبا بكم في تطبيق كشف اللغات. هذا النص مكتوب باللغة العربية الفصحى' },
  { lang: 'Spanish', text: 'Hola amigos! España es un país maravilloso con playas hermosas y comida deliciosa.' },
  { lang: 'Chinese', text: '这是一个中文测试句子。中国有着悠久的历史和灿烂的文化传统。' },
  { lang: 'Japanese', text: '日本は美しい国です。桜の花が春に咲きます。富士山は日本の象徴です。' }
]

export default function App() {
  const [text, setText] = useState('')
  const [model, setModel] = useState('naive_bayes')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const detectLanguage = async () => {
    if (!text.trim()) return
    
    setLoading(true)
    setError(null)
    
    try {
      // Dev: localhost:5000, Prod: same domain
      const API_URL = import.meta.env.DEV ? 'http://localhost:5000' : ''
      
      const response = await fetch(`${API_URL}/api/detect`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text, model })
      })
      
      if (!response.ok) throw new Error('Detection failed')
      
      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError('Failed to detect language. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && e.ctrlKey) {
      detectLanguage()
    }
  }

  return (
    <div className="app">
      {/* Background */}
      <div className="bg-noise"></div>
      <div className="bg-gradient"></div>
      
      {/* Navbar */}
      <nav className="navbar">
        <div className="nav-brand">
          <div className="nav-logo">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="12" cy="12" r="10"/>
              <path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
            </svg>
          </div>
          <span className="nav-title">LangDetect</span>
        </div>
        <div className="nav-links">
          <span className="nav-badge">28 Languages</span>
          <a href="https://github.com" target="_blank" rel="noopener noreferrer" className="nav-link">
            <svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20">
              <path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0 0 24 12c0-6.63-5.37-12-12-12z"/>
            </svg>
          </a>
        </div>
      </nav>

      {/* Hero */}
      <header className="hero">
        <div className="hero-badge">
          <span className="hero-badge-dot"></span>
          Powered by Machine Learning
        </div>
        <h1 className="hero-title">
          Detect any <span className="gradient-text">language</span> instantly
        </h1>
        <p className="hero-subtitle">
          Advanced language detection with support for 28 languages. 
          Fast, accurate, and completely free.
        </p>
      </header>

      {/* Main Content */}
      <main className="main">
        <div className="container">
          <div className="grid">
            {/* Input Section */}
            <div className="input-section">
              <div className="card">
                <div className="card-header">
                  <h2 className="card-title">Input Text</h2>
                  <span className="card-hint">Ctrl + Enter to detect</span>
                </div>
                
                <textarea
                  className="textarea"
                  value={text}
                  onChange={(e) => setText(e.target.value)}
                  onKeyDown={handleKeyDown}
                  placeholder="Type or paste text in any language..."
                  rows={6}
                />

                <div className="input-footer">
                  <div className="select-wrapper">
                    <label className="select-label">Model</label>
                    <select 
                      className="select"
                      value={model} 
                      onChange={(e) => setModel(e.target.value)}
                    >
                      <option value="naive_bayes">Naive Bayes</option>
                      <option value="logistic_regression">Logistic Regression</option>
                      <option value="svm">SVM</option>
                    </select>
                  </div>
                  
                  <button 
                    className={`btn btn-primary ${loading ? 'loading' : ''}`}
                    onClick={detectLanguage}
                    disabled={loading || !text.trim()}
                  >
                    {loading ? (
                      <span className="spinner"></span>
                    ) : (
                      <>
                        Detect
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="btn-icon">
                          <path d="M5 12h14M12 5l7 7-7 7"/>
                        </svg>
                      </>
                    )}
                  </button>
                </div>
              </div>

              {/* Examples */}
              <div className="examples">
                <span className="examples-label">Try an example:</span>
                <div className="examples-list">
                  {examples.map((ex, i) => (
                    <button
                      key={i}
                      className="example-chip"
                      onClick={() => setText(ex.text)}
                    >
                      {ex.lang}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            {/* Result Section */}
            <div className="result-section">
              {error && (
                <div className="error-card">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <circle cx="12" cy="12" r="10"/>
                    <path d="M15 9l-6 6M9 9l6 6"/>
                  </svg>
                  <span>{error}</span>
                </div>
              )}

              {result && !error && (
                <div className="result-card">
                  <div className="result-header">
                    <span className="result-flag">{result.flag}</span>
                    <h2 className="result-language">{result.name}</h2>
                    <span className="result-code">
                      <span className="result-code-dot"></span>
                      {result.code.toUpperCase()}
                    </span>
                  </div>

                  {result.probabilities?.length > 0 && (
                    <div className="result-body">
                      <h3 className="prob-title">Confidence Scores</h3>
                      <div className="prob-list">
                        {result.probabilities.map((prob, i) => (
                          <div key={i} className="prob-item">
                            <span className="prob-rank">{String(i + 1).padStart(2, '0')}</span>
                            <span className="prob-flag">{prob.flag}</span>
                            <div className="prob-info">
                              <span className="prob-name">{prob.name}</span>
                              <div className="prob-bar-bg">
                                <div 
                                  className="prob-bar" 
                                  style={{ width: `${prob.confidence}%` }}
                                ></div>
                              </div>
                            </div>
                            <span className="prob-value">{prob.confidence.toFixed(1)}%</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {!result.probabilities?.length && (
                    <div className="result-body">
                      <p className="no-prob">SVM doesn't provide probability scores</p>
                    </div>
                  )}
                </div>
              )}

              {!result && !error && (
                <div className="empty-state">
                  <div className="empty-icon">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                      <circle cx="12" cy="12" r="10"/>
                      <path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
                    </svg>
                  </div>
                  <h3 className="empty-title">Ready to detect</h3>
                  <p className="empty-subtitle">Enter text and click detect to analyze the language</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </main>

      {/* Languages Grid */}
      <section className="languages-section">
        <div className="container">
          <div className="languages-header">
            <h2 className="languages-title">Supported Languages</h2>
            <span className="languages-count">28 languages</span>
          </div>
          <div className="languages-grid">
            {Object.entries(languages).map(([code, { name, flag }]) => (
              <div key={code} className="lang-item">
                <span className="lang-flag">{flag}</span>
                <span className="lang-name">{name}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="container">
          <p className="footer-text">
            Built with React & Machine Learning — Open Source
          </p>
        </div>
      </footer>
    </div>
  )
}