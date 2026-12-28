import { Camera } from 'lucide-react'
import { useApp } from '../context/AppContext'
import UploadButton from '../components/UploadButton'
export default function HomeScreen({ go, onImage, onError }) {
  const { t } = useApp()
  return (
    <section className="text-center">
      <svg viewBox="0 0 200 110" className="mx-auto mb-6 w-56" aria-hidden="true">
        <g fill="none" stroke="#3f9142" strokeWidth="4" strokeLinecap="round"><path d="M100 108C98 70 80 45 40 38"/><path d="M100 108C100 60 112 25 150 14"/><path d="M100 108C108 80 130 66 170 70"/></g>
        <g fill="#e9b949">{[[40,38],[50,37],[61,42],[47,46],[150,14],[140,15],[132,23],[145,26]].map(([x,y]) => <ellipse key={x+'-'+y} cx={x} cy={y+4} rx="3.5" ry="7" transform={`rotate(25 ${x} ${y+4})`}/>)}</g>
      </svg>
      <h1 className="text-2xl font-extrabold leading-snug sm:text-4xl">{t.tag}</h1>
      <p className="mt-4 text-lg font-semibold text-paddy dark:text-green-400">{t.welcome}</p>
      <p className="mx-auto mt-2 max-w-md leading-relaxed opacity-80">{t.intro}</p>
      <div className="mx-auto mt-8 flex max-w-xs flex-col gap-3">
        <button className="btn primary text-lg" onClick={() => go('camera')}><Camera/>{t.scan}</button>
        <UploadButton onImage={onImage} onError={onError}/>
      </div>
    </section>
  )
}
