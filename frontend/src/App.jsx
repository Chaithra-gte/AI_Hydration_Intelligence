import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { Droplets, Activity, Wind, Coffee, Moon, MapPin, Gauge, Info, AlertTriangle, CheckCircle } from 'lucide-react'

const App = () => {
  const [formData, setFormData] = useState({
    age: 30,
    gender: 0,
    weight: 70,
    height: 175,
    steps: 8000,
    workout_duration: 45,
    sweat_level: 0.5,
    sleep_hours: 7,
    caffeine_intake: 200,
    location: 'London',
    history_7_days_avg: 2000
  })

  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: name === 'location' ? value : parseFloat(value)
    }))
  }

  const predict = async () => {
    setLoading(true)
    setError(null)
    try {
      const response = await axios.post('http://localhost:8000/predict', formData)
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to connect to the AI Engine. Is the backend running?')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <header style={{ textAlign: 'center', marginBottom: '3rem' }}>
        <h1 className="gradient-text" style={{ fontSize: '3rem', marginBottom: '0.5rem' }}>Hydration Intelligence</h1>
        <p style={{ color: 'var(--text-muted)' }}>AI-Powered Personalized Water Intake Ecosystem</p>
      </header>

      <div className="grid grid-2">
        {/* Input Form */}
        <div className="glass-card" style={{ padding: '2rem' }}>
          <h2 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1.5rem' }}>
            <Activity size={24} color="var(--primary)" /> Biometric & Lifestyle
          </h2>

          <div className="grid grid-2" style={{ gap: '1rem' }}>
            <div>
              <label>Age</label>
              <input type="number" name="age" value={formData.age} onChange={handleInputChange} />
            </div>
            <div>
              <label>Gender (0:M, 1:F)</label>
              <select name="gender" value={formData.gender} onChange={handleInputChange}>
                <option value={0}>Male</option>
                <option value={1}>Female</option>
              </select>
            </div>
            <div>
              <label>Weight (kg)</label>
              <input type="number" name="weight" value={formData.weight} onChange={handleInputChange} />
            </div>
            <div>
              <label>Height (cm)</label>
              <input type="number" name="height" value={formData.height} onChange={handleInputChange} />
            </div>
            <div>
              <label>Daily Steps</label>
              <input type="number" name="steps" value={formData.steps} onChange={handleInputChange} />
            </div>
            <div>
              <label>Workout (min)</label>
              <input type="number" name="workout_duration" value={formData.workout_duration} onChange={handleInputChange} />
            </div>
            <div>
              <label>Sweat Level (0-1)</label>
              <input type="range" name="sweat_level" min="0" max="1" step="0.1" value={formData.sweat_level} onChange={handleInputChange} />
            </div>
            <div>
              <label>Sleep (hours)</label>
              <input type="number" name="sleep_hours" value={formData.sleep_hours} onChange={handleInputChange} />
            </div>
            <div>
              <label>Caffeine (mg)</label>
              <input type="number" name="caffeine_intake" value={formData.caffeine_intake} onChange={handleInputChange} />
            </div>
            <div>
              <label>Location</label>
              <input type="text" name="location" value={formData.location} onChange={handleInputChange} />
            </div>
            <div style={{ gridColumn: 'span 2' }}>
              <label>Past 7 Days Avg Intake (ml)</label>
              <input type="number" name="history_7_days_avg" value={formData.history_7_days_avg} onChange={handleInputChange} />
            </div>
          </div>

          <button onClick={predict} disabled={loading} style={{ width: '100%', marginTop: '2rem' }}>
            {loading ? 'Analyzing with AI...' : 'Recalculate AI Predictions'}
          </button>

          {error && <p style={{ color: 'var(--accent-red)', marginTop: '1rem', textAlign: 'center' }}>{error}</p>}
        </div>

        {/* Results Dashboard */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
          {result ? (
            <>
              {/* Main Score Card */}
              <div className="glass-card" style={{ padding: '2rem', textAlign: 'center', borderTop: '4px solid var(--primary)' }}>
                <Droplets size={48} color="var(--primary)" style={{ marginBottom: '1rem' }} />
                <h3 style={{ margin: 0, color: 'var(--text-muted)' }}>Daily Water Target</h3>
                <div style={{ fontSize: '3.5rem', fontWeight: '800' }}>{result.target_intake_ml} <span style={{ fontSize: '1.2rem', color: 'var(--text-muted)' }}>ml</span></div>

                <div style={{ marginTop: '1.5rem', display: 'flex', justifyContent: 'center', gap: '1rem' }}>
                  <div className="glass-card" style={{ padding: '1rem', flex: 1 }}>
                    <div style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>{result.hydration_score}%</div>
                    <label>Hydration Score</label>
                  </div>
                  <div className="glass-card" style={{ padding: '1rem', flex: 1 }}>
                    <div className={`badge badge-${result.dehydration_risk.toLowerCase()}`}>
                      {result.dehydration_risk}
                    </div>
                    <label>Risk Level</label>
                  </div>
                </div>
              </div>

              {/* Tips Card */}
              <div className="glass-card" style={{ padding: '2rem' }}>
                <h3 style={{ margin: '0 0 1rem 0', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <Info size={20} color="var(--primary)" /> AI Suggestions
                </h3>
                <ul style={{ paddingLeft: '1.2rem', margin: 0 }}>
                  {result.tips.map((tip, i) => (
                    <li key={i} style={{ marginBottom: '0.8rem', color: tip.includes('CRITICAL') ? '#fca5a5' : 'inherit' }}>{tip}</li>
                  ))}
                </ul>
                <div style={{ marginTop: '1.5rem', padding: '1rem', background: 'rgba(59, 130, 246, 0.1)', borderRadius: '0.75rem', border: '1px solid rgba(59, 130, 246, 0.2)' }}>
                  <strong style={{ display: 'block', marginBottom: '0.25rem' }}>Next Drink Recommendation:</strong>
                  {result.next_drink.amount_ml}ml {result.next_drink.time}
                </div>
              </div>

              {/* Environment Card */}
              <div className="glass-card" style={{ padding: '2rem' }}>
                <h3 style={{ margin: '0 0 1rem 0', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <MapPin size={20} color="var(--secondary)" /> Environmental Data
                </h3>
                <div className="grid grid-2">
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <Wind size={20} color="var(--text-muted)" />
                    <div>
                      <div style={{ fontWeight: 'bold' }}>{result.environment.temperature}°C</div>
                      <label>Temperature</label>
                    </div>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <Droplets size={20} color="var(--text-muted)" />
                    <div>
                      <div style={{ fontWeight: 'bold' }}>{result.environment.humidity}%</div>
                      <label>Humidity</label>
                    </div>
                  </div>
                  <div style={{ gridColumn: 'span 2', marginTop: '0.5rem', color: 'var(--text-muted)', fontSize: '0.8rem' }}>
                    * Dynamically fetched for {result.environment.location}
                  </div>
                </div>
              </div>
            </>
          ) : (
            <div className="glass-card" style={{ padding: '4rem', textAlign: 'center', color: 'var(--text-muted)' }}>
              <Gauge size={64} style={{ marginBottom: '1.5rem', opacity: 0.2 }} />
              <p>Enter your details and click calculate to generate AI hydration insights.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default App
