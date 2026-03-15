import { useRef } from 'react'

export function CSVUpload({ onUpload, loading }) {
  const inputRef = useRef(null)

  const handleFile = (file) => {
    if (!file || !file.name.toLowerCase().endsWith('.csv')) return
    onUpload(file)
  }

  const onDrop = (e) => {
    e.preventDefault()
    const file = e.dataTransfer?.files?.[0]
    handleFile(file)
  }

  const onDragOver = (e) => {
    e.preventDefault()
    e.currentTarget?.classList.add('dragover')
  }

  const onDragLeave = (e) => {
    e.currentTarget?.classList.remove('dragover')
  }

  return (
    <>
      <h2>Upload customer data</h2>
      <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', marginBottom: '1rem' }}>
        Upload a CSV with columns: CustomerID, Age, Gender, Region, TenureMonths, PlanType, MonthlyCharges, DataUsageGB
      </p>
      <div
        className="upload-zone"
        onDrop={onDrop}
        onDragOver={onDragOver}
        onDragLeave={onDragLeave}
        onClick={() => inputRef.current?.click()}
      >
        <input
          ref={inputRef}
          type="file"
          accept=".csv"
          onChange={(e) => handleFile(e.target.files?.[0])}
        />
        {loading ? (
          <span>Processing…</span>
        ) : (
          <span>Drop a CSV file here or click to browse</span>
        )}
      </div>
    </>
  )
}
