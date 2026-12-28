import { useEffect, useRef, useState } from 'react'
import { Camera, SwitchCamera } from 'lucide-react'
import { useApp } from '../context/AppContext'
import UploadButton from '../components/UploadButton'
export default function CameraScreen({ onImage, onError }) {
  const { t } = useApp(), video = useRef()
  const [facing, setFacing] = useState('environment'), [attempt, setAttempt] = useState(0)
  const [ready, setReady] = useState(false), [error, setError] = useState(null), [many, setMany] = useState(false)
  useEffect(() => {
    let stream, cancelled = false
    setReady(false); setError(null)
    const stop = () => stream?.getTracks().forEach(x => x.stop())
    async function start() {
      try {
        if (!navigator.mediaDevices?.getUserMedia) return setError('eCamera')
        stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: facing, width: { ideal: 1280 } }, audio: false })
        if (cancelled) return stop()
        video.current.srcObject = stream
        const devices = await navigator.mediaDevices.enumerateDevices()
        if (!cancelled) setMany(devices.filter(d => d.kind === 'videoinput').length > 1)
      } catch (e) {
        if (!cancelled) setError(e.name === 'NotAllowedError' ? 'eDenied' : e.name === 'NotFoundError' ? 'eNone' : 'eCamera')
      }
    }
    start()
    return () => { cancelled = true; stop() }
  }, [facing, attempt])
  const capture = () => {
    const v = video.current, c = document.createElement('canvas')
    c.width = v.videoWidth; c.height = v.videoHeight
    c.getContext('2d').drawImage(v, 0, 0)
    onImage(c.toDataURL('image/jpeg', 0.9))
  }
  return (
    <section className="flex flex-col items-center gap-4 text-center">
      <p className="text-lg font-semibold">{t.frame}</p>
      {error ? (
        <div role="alert" className="rounded-2xl bg-amber-100 p-5 text-amber-950"><p>{t[error]}</p>
          <button className="btn primary mt-3" onClick={() => setAttempt(a => a + 1)}>{t.retry}</button></div>
      ) : (
        <div className="relative w-full overflow-hidden rounded-3xl bg-black">
          <video ref={video} autoPlay playsInline muted onLoadedMetadata={() => setReady(true)} className="mx-auto max-h-[60vh] min-h-[16rem] w-full object-contain"/>
          <div className="pointer-events-none absolute inset-6 rounded-3xl border-4 border-dashed border-white/80"/>
          {!ready && <p className="absolute inset-0 grid place-items-center text-white">{t.loading}</p>}
        </div>
      )}
      <div className="flex flex-wrap justify-center gap-3">
        {!error && <button className="btn primary px-10 text-lg" disabled={!ready} onClick={capture}><Camera/>{t.capture}</button>}
        {!error && many && <button className="btn secondary" onClick={() => setFacing(f => f === 'user' ? 'environment' : 'user')}><SwitchCamera size={20}/>{t.switch}</button>}
        <UploadButton onImage={onImage} onError={onError}/>
      </div>
    </section>
  )
}
