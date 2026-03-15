export function KPICards({ totalCustomers, predictions, modelMetrics }) {
  const probs = predictions.filter((p) => p != null && Number.isFinite(p))
  const avgChurn = probs.length ? probs.reduce((a, b) => a + b, 0) / probs.length : 0
  const predictedChurnPct = (avgChurn * 100).toFixed(1)
  const highRiskCount = probs.filter((p) => p >= 0.5).length

  return (
    <section className="card">
      <h2>Key metrics</h2>
      <div className="kpi-grid">
        <div className="kpi-box">
          <div className="value">{totalCustomers}</div>
          <div className="label">Total customers</div>
        </div>
        <div className="kpi-box">
          <div className="value">{predictedChurnPct}%</div>
          <div className="label">Avg. predicted churn</div>
        </div>
        <div className="kpi-box">
          <div className="value">{highRiskCount}</div>
          <div className="label">High-risk (≥50%)</div>
        </div>
        {modelMetrics && (
          <>
            <div className="kpi-box">
              <div className="value">{(modelMetrics.accuracy * 100).toFixed(1)}%</div>
              <div className="label">Model accuracy</div>
            </div>
            <div className="kpi-box">
              <div className="value">{(modelMetrics.roc_auc * 100).toFixed(1)}%</div>
              <div className="label">ROC AUC</div>
            </div>
          </>
        )}
      </div>
    </section>
  )
}
