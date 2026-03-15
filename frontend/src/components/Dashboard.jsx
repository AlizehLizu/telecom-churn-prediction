import { useEffect, useMemo, useState } from 'react'
import { CSVUpload } from './CSVUpload'
import { KPICards } from './KPICards'
import { ChurnChart } from './ChurnChart'
import { HighRiskTable } from './HighRiskTable'
import { RetentionRecommendations } from './RetentionRecommendations'
import { FilterBar } from './FilterBar'

export function Dashboard({
  API_BASE,
  predictions,
  recommendations,
  metrics,
  rawRows,
  loading,
  error,
  onUpload,
  onLoadMetrics,
}) {
  const [regionFilter, setRegionFilter] = useState('')
  const [planFilter, setPlanFilter] = useState('')
  const [dataUsageMin, setDataUsageMin] = useState('')
  const [dataUsageMax, setDataUsageMax] = useState('')

  useEffect(() => {
    onLoadMetrics()
  }, [onLoadMetrics])

  const merged = useMemo(() => {
    if (!rawRows.length || !predictions.length) return []
    return rawRows.map((row, i) => ({
      ...row,
      churn_probability: predictions[i]?.churn_probability ?? null,
      recommendation: recommendations[i]?.recommendation ?? '',
    }))
  }, [rawRows, predictions, recommendations])

  const filtered = useMemo(() => {
    let list = merged
    if (regionFilter) list = list.filter((r) => r.Region === regionFilter)
    if (planFilter) list = list.filter((r) => r.PlanType === planFilter)
    const gb = (v) => parseFloat(v)
    if (dataUsageMin !== '') {
      const min = parseFloat(dataUsageMin)
      if (!Number.isNaN(min)) list = list.filter((r) => gb(r.DataUsageGB) >= min)
    }
    if (dataUsageMax !== '') {
      const max = parseFloat(dataUsageMax)
      if (!Number.isNaN(max)) list = list.filter((r) => gb(r.DataUsageGB) <= max)
    }
    return list
  }, [merged, regionFilter, planFilter, dataUsageMin, dataUsageMax])

  const highRisk = useMemo(
    () => filtered.filter((r) => (r.churn_probability ?? 0) >= 0.5).sort((a, b) => (b.churn_probability ?? 0) - (a.churn_probability ?? 0)),
    [filtered]
  )

  const regions = useMemo(() => [...new Set(merged.map((r) => r.Region).filter(Boolean))].sort(), [merged])
  const plans = useMemo(() => [...new Set(merged.map((r) => r.PlanType).filter(Boolean))].sort(), [merged])

  return (
    <main>
      <section className="card">
        <CSVUpload onUpload={onUpload} loading={loading} />
        {error && <div className="error-msg">{error}</div>}
      </section>

      {predictions.length > 0 && (
        <>
          <KPICards
            totalCustomers={filtered.length}
            predictions={filtered.map((r) => r.churn_probability).filter((p) => p != null)}
            modelMetrics={metrics}
          />

          <section className="card">
            <h2>Churn probability distribution</h2>
            <ChurnChart predictions={filtered.map((r) => r.churn_probability).filter((p) => p != null)} />
          </section>

          <section className="card">
            <h2>Filters</h2>
            <FilterBar
              regions={regions}
              plans={plans}
              regionFilter={regionFilter}
              planFilter={planFilter}
              dataUsageMin={dataUsageMin}
              dataUsageMax={dataUsageMax}
              onRegionChange={setRegionFilter}
              onPlanChange={setPlanFilter}
              onDataUsageMinChange={setDataUsageMin}
              onDataUsageMaxChange={setDataUsageMax}
            />
          </section>

          <section className="card">
            <h2>High-risk customers (churn probability ≥ 50%)</h2>
            <HighRiskTable rows={highRisk} />
          </section>

          <section className="card">
            <h2>Retention recommendations</h2>
            <RetentionRecommendations rows={filtered} />
          </section>
        </>
      )}
    </main>
  )
}
