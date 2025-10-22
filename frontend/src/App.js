import React, {useState} from 'react'
import './index.css'

const presets = [
  {label: 'Friendly', text: 'Thanks for the update, this is helpful!'},
  {label: 'Neutral', text: 'I think this is okay.'},
  {label: 'Toxic', text: 'You are the worst and I hate this.'}
]

function App(){
  const [text, setText] = useState(presets[0].text)
  const [result, setResult] = useState(null)
  const [epsilon, setEpsilon] = useState(1.0)
  const [loading, setLoading] = useState(false)

  async function check(){
    setLoading(true)
    try{
      const resp = await fetch('/api/predict', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({text, epsilon})
      })
      const data = await resp.json()
      setResult(data)
    }catch(e){
      setResult({error: 'Network error'})
    }finally{
      setLoading(false)
    }
  }

  return (
    <div style={{display:'flex', justifyContent:'center', padding:30, background:'#f4f6f8', minHeight:'100vh'}}>
      <div style={{width:800, background:'#fff', padding:24, borderRadius:10, boxShadow:'0 6px 18px rgba(0,0,0,0.08)'}}>
        <h1 style={{marginTop:0}}>Text Moderation — Privacy-aware</h1>
        <p style={{color:'#666'}}>Type a message and see a safety classification (Safe / Toxic). Differential privacy noise can be applied to scores.</p>

        <div style={{display:'flex', gap:12}}>
          <div style={{flex:1}}>
            <label style={{fontWeight:600}}>Message</label>
            <textarea rows={6} style={{width:'100%', padding:12, fontSize:15}} value={text} onChange={e=>setText(e.target.value)} />
            <div style={{marginTop:8, display:'flex', gap:8}}>
              {presets.map(p=> (
                <button key={p.label} onClick={()=>setText(p.text)} style={{padding:'6px 10px', borderRadius:6, border:'1px solid #ddd', background:'#fff'}}>{p.label}</button>
              ))}
            </div>
            <div style={{marginTop:16}}>
              <label style={{fontWeight:600}}>Differential Privacy (epsilon): <span style={{fontWeight:700}}>{epsilon}</span></label>
              <input type="range" min="0.1" max="5" step="0.1" value={epsilon} onChange={e=>setEpsilon(parseFloat(e.target.value))} style={{width:'100%'}} />
            </div>
            <div style={{marginTop:12, display:'flex', gap:12}}>
              <button onClick={check} style={{padding:'10px 16px', background:'#0b5fff', color:'#fff', border:'none', borderRadius:8}} disabled={loading}>{loading? 'Checking...' : 'Check message'}</button>
              <button onClick={()=>{ setText(''); setResult(null); }} style={{padding:'10px 16px', border:'1px solid #ddd', borderRadius:8}}>Clear</button>
            </div>
          </div>

          <div style={{width:320}}>
            <label style={{fontWeight:600}}>Result</label>
            <div style={{marginTop:8}}>
              {result ? (
                result.error ? (
                  <div style={{padding:12, borderRadius:8, background:'#fff3f3', color:'#8b0000'}}>{result.error}</div>
                ) : (
                  <div style={{padding:14, borderRadius:8, background: result.prediction? '#fff0f0' : '#f0fff4', border: '1px solid #eee'}}>
                    <div style={{fontSize:18, fontWeight:700, color: result.prediction? '#b00000' : '#0b8a3e' }}>{result.prediction? 'Toxic' : 'Safe'}</div>
                    <div style={{marginTop:6}}>Score: <strong>{(result.score||0).toFixed(3)}</strong></div>
                    <div style={{marginTop:12}}>
                      <div style={{fontWeight:600}}>Explanations (top tokens)</div>
                      <ul>
                        {result.explanations && result.explanations.length>0 ? (
                          result.explanations.map((e, i)=> (
                            <li key={i}><code style={{background:'#fafafa',padding:'2px 6px',borderRadius:4}}>{e.token}</code> — {e.contribution.toFixed(4)}</li>
                          ))
                        ) : (<li style={{color:'#666'}}>No explanation available</li>)}
                      </ul>
                    </div>
                  </div>
                )
              ) : (
                <div style={{padding:12, borderRadius:8, background:'#fff', color:'#666'}}>No result yet — run a check.</div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
