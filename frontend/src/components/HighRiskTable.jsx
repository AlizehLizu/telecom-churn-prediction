function riskBadge(p) {
  if (p >= 0.8) return 'high'
  if (p >= 0.5) return 'medium'
  return 'low'
}

export function HighRiskTable({ rows }) {
  if (!rows.length) {
    return <p style={{ color: 'var(--text-muted)' }}>No high-risk customers in the current filter.</p>
  }

  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Customer ID</th>
            <th>Region</th>
            <th>Plan</th>
            <th>Tenure (mo)</th>
            <th>Monthly charges</th>
            <th>Data (GB)</th>
            <th>Churn probability</th>
            <th>Recommendation</th>
          </tr>
        </thead>
        <tbody>
          {rows.slice(0, 100).map((r, i) => (
            <tr key={r.CustomerID || i}>
              <td>{r.CustomerID ?? '—'}</td>
              <td>{r.Region ?? '—'}</td>
              <td>{r.PlanType ?? '—'}</td>
              <td>{r.TenureMonths ?? '—'}</td>
              <td>{r.MonthlyCharges ?? '—'}</td>
              <td>{r.DataUsageGB ?? '—'}</td>
              <td>
                <span className={`badge ${riskBadge(r.churn_probability)}`}>
                  {(r.churn_probability != null ? (r.churn_probability * 100).toFixed(1) : '—')}%
                </span>
              </td>
              <td style={{ fontSize: '0.85rem', maxWidth: 280 }}>{r.recommendation ?? '—'}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {rows.length > 100 && (
        <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', marginTop: '0.5rem' }}>
          Showing first 100 of {rows.length} high-risk customers.
        </p>
      )}
    </div>
  )
}
