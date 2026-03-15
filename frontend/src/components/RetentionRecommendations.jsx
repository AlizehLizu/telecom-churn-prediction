import { useMemo } from 'react'

const BANDS = [
  { label: '> 80%', bandClass: 'high', rec: 'Offer 30% discount and free weekend data bundle', action: 'Prioritize: call or email with offer within 24–48 hours.' },
  { label: '50–80%', bandClass: 'medium', rec: 'Offer 15% discount and loyalty points', action: 'Add to next campaign; consider in-app or SMS offer.' },
  { label: '< 50%', bandClass: 'low', rec: 'Send thank-you message and personalized tips', action: 'Include in regular nurture; no urgent offer needed.' },
]

export function RetentionRecommendations({ rows }) {
  const byBand = useMemo(() => {
    const map = { '> 80%': 0, '50–80%': 0, '< 50%': 0 }
    rows.forEach((r) => {
      const p = r.churn_probability
      if (p == null) return
      if (p > 0.8) map['> 80%']++
      else if (p >= 0.5) map['50–80%']++
      else map['< 50%']++
    })
    return BANDS.map((b) => ({ ...b, count: map[b.label] }))
  }, [rows])

  const total = byBand.reduce((s, b) => s + b.count, 0)

  return (
    <>
      <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', marginBottom: '0.5rem' }}>
        Business-driven actions by churn probability band. Use these in your CRM, campaigns, or retention workflows.
      </p>
      {total > 0 && (
        <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', marginBottom: '1rem' }}>
          Total customers in this view: <strong style={{ color: 'var(--text)' }}>{total}</strong>
        </p>
      )}
      <ul className="recommendation-list recommendation-bands">
        {byBand.map((b) => (
          <li key={b.label}>
            <span className={`prob badge ${b.bandClass}`}>
              {b.label} <span className="count">(n={b.count})</span>
            </span>
            <div className="rec-block">
              <div className="rec">{b.rec}</div>
              <div className="action">{b.action}</div>
            </div>
          </li>
        ))}
      </ul>
      <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', marginTop: '1rem' }}>
        → Apply these actions in your marketing automation or CRM (e.g. segment by band and run targeted campaigns).
      </p>
    </>
  )
}
