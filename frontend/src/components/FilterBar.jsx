export function FilterBar({
  regions,
  plans,
  regionFilter,
  planFilter,
  dataUsageMin,
  dataUsageMax,
  onRegionChange,
  onPlanChange,
  onDataUsageMinChange,
  onDataUsageMaxChange,
}) {
  return (
    <div className="filter-bar">
      <label>
        Region
        <select value={regionFilter} onChange={(e) => onRegionChange(e.target.value)}>
          <option value="">All</option>
          {regions.map((r) => (
            <option key={r} value={r}>{r}</option>
          ))}
        </select>
      </label>
      <label>
        Plan
        <select value={planFilter} onChange={(e) => onPlanChange(e.target.value)}>
          <option value="">All</option>
          {plans.map((p) => (
            <option key={p} value={p}>{p}</option>
          ))}
        </select>
      </label>
      <label>
        Data usage (GB) min
        <input
          type="number"
          min="0"
          step="0.1"
          placeholder="Min"
          value={dataUsageMin}
          onChange={(e) => onDataUsageMinChange(e.target.value)}
          style={{
            width: 80,
            padding: '0.4rem 0.6rem',
            background: 'var(--bg)',
            border: '1px solid var(--border)',
            borderRadius: 6,
            color: 'var(--text)',
          }}
        />
      </label>
      <label>
        max
        <input
          type="number"
          min="0"
          step="0.1"
          placeholder="Max"
          value={dataUsageMax}
          onChange={(e) => onDataUsageMaxChange(e.target.value)}
          style={{
            width: 80,
            padding: '0.4rem 0.6rem',
            background: 'var(--bg)',
            border: '1px solid var(--border)',
            borderRadius: 6,
            color: 'var(--text)',
          }}
        />
      </label>
    </div>
  )
}
