import { useState, useCallback } from 'react'
import { Dashboard } from './components/Dashboard'
import { Header } from './components/Header'
import './App.css'

const API_BASE = import.meta.env.VITE_API_URL || '/api'

export { API_BASE }
export default function App() {
  const [predictions, setPredictions] = useState([])
  const [recommendations, setRecommendations] = useState([])
  const [metrics, setMetrics] = useState(null)
  const [rawRows, setRawRows] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const fetchMetrics = useCallback(async () => {
    try {
      const r = await fetch(`${API_BASE}/metrics`)
      if (!r.ok) throw new Error(await r.text())
      const data = await r.json()
      setMetrics(data)
      return data
    } catch (e) {
      setError(e.message)
      setMetrics(null)
      return null
    }
  }, [])

  const uploadAndPredict = useCallback(async (file) => {
    setError(null)
    setLoading(true)
    try {
      const form = new FormData()
      form.append('file', file)
      const [predRes, recRes] = await Promise.all([
        fetch(`${API_BASE}/predict`, { method: 'POST', body: form }),
        fetch(`${API_BASE}/recommendation`, { method: 'POST', body: form }),
      ])
      if (!predRes.ok) throw new Error(await predRes.text())
      if (!recRes.ok) throw new Error(await recRes.text())
      const predData = await predRes.json()
      const recData = await recRes.json()
      setPredictions(predData.predictions || [])
      setRecommendations(recData.recommendations || [])
      // Parse CSV for raw rows (for table and filters)
      const text = await file.text()
      const lines = text.trim().split(/\r?\n/)
      const header = lines[0].split(',').map((h) => h.trim())
      const rows = lines.slice(1).map((line) => {
        const values = line.split(',').map((v) => v.trim())
        const obj = {}
        header.forEach((h, i) => { obj[h] = values[i] ?? '' })
        return obj
      })
      setRawRows(rows)
    } catch (e) {
      setError(e.message)
      setPredictions([])
      setRecommendations([])
      setRawRows([])
    } finally {
      setLoading(false)
    }
  }, [])

  return (
    <div className="app">
      <Header />
      <Dashboard
        API_BASE={API_BASE}
        predictions={predictions}
        recommendations={recommendations}
        metrics={metrics}
        rawRows={rawRows}
        loading={loading}
        error={error}
        onUpload={uploadAndPredict}
        onLoadMetrics={fetchMetrics}
      />
    </div>
  )
}
