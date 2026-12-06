import { useState } from 'react'
import { ShieldCheck, GitPullRequest, Code2, AlertTriangle, Play, Github, Sparkles } from 'lucide-react'

const sample = `password = "admin12345"
def calculate(user_input):
    result = eval(user_input)
    try:
        return result
    except:
        return None
`

export default function App() {
  const [language, setLanguage] = useState('python')
  const [filename, setFilename] = useState('sample.py')
  const [code, setCode] = useState(sample)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function runReview() {
    setLoading(true); setError(''); setResult(null)
    try {
      const response = await fetch('http://127.0.0.1:8000/api/review', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ language, filename, code })
      })
      if (!response.ok) throw new Error(`Backend returned ${response.status}`)
      setResult(await response.json())
    } catch (e) {
      setError('Backend se connection nahi ho paaya. Check karo ki Python API running hai.')
    } finally { setLoading(false) }
  }

  return <div className="shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-icon"><ShieldCheck size={22}/></div><div><b>PR Sentinel</b><small>AI CODE REVIEW</small></div></div>
      <div className="nav active"><GitPullRequest size={18}/> Code Review</div>
      <div className="nav muted"><Github size={18}/> GitHub Integration <span className="soon">SOON</span></div>
      <div className="nav muted"><Sparkles size={18}/> Review History <span className="soon">SOON</span></div>
      <div className="side-note"><b>GitHub-first workflow</b><p>Connect a repository and review pull requests directly from GitHub. App installation is the next integration milestone.</p></div>
      <small className="version">STARTER · v0.1.0</small>
    </aside>
    <main className="main">
      <header><div><span className="eyebrow">DEVELOPER WORKSPACE</span><h1>AI Pull Request Reviewer</h1><p>Find risky patterns and get clear, evidence-based review suggestions.</p></div><div className="status"><i/> Local workspace</div></header>
      <section className="stats">
        <div className="stat"><span>SUPPORTED LANGUAGES</span><b><Code2/> Python + C++</b></div>
        <div className="stat"><span>ANALYSIS MODE</span><b><ShieldCheck/> Static + optional AI</b></div>
        <div className="stat"><span>GITHUB PR</span><b><GitPullRequest/> Integration scaffold</b></div>
      </section>
      <section className="workspace">
        <div className="panel editor">
          <div className="panel-head"><div><span className="eyebrow">INPUT</span><h2>Review source code</h2></div><span className="pill">No code execution</span></div>
          <div className="controls">
            <label>Language<select value={language} onChange={e=>{setLanguage(e.target.value);setFilename(e.target.value==='python'?'sample.py':'sample.cpp')}}><option value="python">Python</option><option value="cpp">C++</option></select></label>
            <label>Filename<input value={filename} onChange={e=>setFilename(e.target.value)}/></label>
          </div>
          <textarea spellCheck="false" value={code} onChange={e=>setCode(e.target.value)} />
          <button className="primary" onClick={runReview} disabled={loading || !code.trim()}><Play size={16}/>{loading?'Reviewing…':'Run AI Review'}</button>
          {error && <p className="error">{error}</p>}
        </div>
        <div className="panel results">
          <div className="panel-head"><div><span className="eyebrow">RESULTS</span><h2>Review findings</h2></div><span className="pill">Evidence-led</span></div>
          {!result && <div className="empty"><div className="empty-icon"><Sparkles size={24}/></div><h3>Ready when you are</h3><p>Run a review to see findings, severity, and suggested fixes here.</p></div>}
          {result && <>
            <div className="summary"><b>{result.summary}</b><span>{result.findings.length} finding(s)</span></div>
            {result.findings.map((f,i)=><article className="finding" key={i}><div><span className={`severity ${f.severity}`}>{f.severity}</span><b>{f.title}</b></div><p>{f.message}</p><small>{f.line ? `Line ${f.line}` : 'General'} · {f.source}</small></article>)}
            {result.ai_review && <div className="ai-box"><b><Sparkles size={15}/> AI review</b><pre>{result.ai_review}</pre></div>}
            {!result.ai_review && <p className="hint">Gemini is not configured. Add GEMINI_API_KEY to the backend environment to enable AI review.</p>}
          </>}
        </div>
      </section>
      <footer><AlertTriangle size={14}/> Starter build: verify every finding manually. GitHub write actions are not enabled yet.</footer>
    </main>
  </div>
}
