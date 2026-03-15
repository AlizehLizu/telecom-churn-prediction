import { useMemo } from 'react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'

const BUCKETS = [
  { name: '0-20%', min: 0, max: 0.2 },
  { name: '20-40%', min: 0.2, max: 0.4 },
  { name: '40-60%', min: 0.4, max: 0.6 },
  { name: '60-80%', min: 0.6, max: 0.8 },
  { name: '80-100%', min: 0.8, max: 1.01 },
]

export function ChurnChart({ predictions }) {
  const data = useMemo(() => {
    const counts = BUCKETS.map((b) => ({ ...b, count: 0, fill: '' }))
    predictions.forEach((p) => {
      const i = BUCKETS.findIndex((b) => p >= b.min && p < b.max)
      if (i >= 0) counts[i].count++
    })
    const colors = ['#3fb950', '#d29922', '#f85149', '#da3633', '#8b0000']
    counts.forEach((c, i) => { c.fill = colors[i] })
    return counts.map(({ name, count, fill }) => ({ name, count, fill }))
  }, [predictions])

  return (
    <div className="chart-container">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={data} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
          <XAxis dataKey="name" tick={{ fill: 'var(--text-muted)', fontSize: 12 }} />
          <YAxis tick={{ fill: 'var(--text-muted)', fontSize: 12 }} />
          <Tooltip
            contentStyle={{ background: 'var(--surface)', border: '1px solid var(--border)' }}
            labelStyle={{ color: 'var(--text)' }}
          />
          <Bar dataKey="count" radius={4}>
            {data.map((entry, index) => (
              <Cell key={index} fill={entry.fill} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
