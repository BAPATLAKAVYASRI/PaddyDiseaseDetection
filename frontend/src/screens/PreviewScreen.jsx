import { useEffect, useState } from 'react'
import { RotateCcw, ScanLine } from 'lucide-react'
import { useApp } from '../context/AppContext'
import { predict } from '../services/predict'
export default function PreviewScreen({ image, onRetake, onResult, onError }) {
  const { t } = useApp()
  const [scanning, setScanning] = useState(false)
  useEffect(() => {
    if (!scanning) return
    let cancelled = false
    predict(image).then(r => !cancelled && onResult(r)).catch(() => { if (!cancelled) { setScanning(false); onError('eScan') } })
    return () => { cancelled = true }
  }, [scanning, image])
  return (
    <section className="flex flex-col items-center gap-4 text-center">
      <div className="relative overflow-hidden rounded-3xl">
        <img src={image} alt="" className="max-h-[60vh]"/>
        {scanning && <div className="scanline"/>}
      </div>
      <p role="status" className="font-semibold">{scanning ? t.scanning : t.ready}</p>
      {!scanning && <div className="flex flex-wrap justify-center gap-3">
        <button className="btn secondary" onClick={onRetake}><RotateCcw size={20}/>{t.retake}</button>
        <button className="btn primary px-10 text-lg" onClick={() => setScanning(true)}><ScanLine/>{t.scanPlant}</button>
      </div>}
    </section>
  )
}
