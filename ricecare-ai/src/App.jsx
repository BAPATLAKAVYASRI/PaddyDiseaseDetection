import { useState } from 'react'
import { useApp } from './context/AppContext'
import Header from './components/Header'
import LanguagePicker from './components/LanguagePicker'
import HomeScreen from './screens/HomeScreen'
import CameraScreen from './screens/CameraScreen'
import PreviewScreen from './screens/PreviewScreen'
import ResultScreen from './screens/ResultScreen'
export default function App() {
  const { t, lang } = useApp()
  const [screen, setScreen] = useState('home'), [image, setImage] = useState(null)
  const [result, setResult] = useState(null), [error, setError] = useState(null)
  const go = s => { setError(null); setScreen(s); scrollTo(0, 0) }
  const onImage = img => { setImage(img); go('preview') }
  return (
    <div className="min-h-screen bg-[#fbfefa] font-sans text-green-950 transition-colors dark:bg-night dark:text-green-50">
      <Header go={go}/>
      <main className="mx-auto max-w-xl px-4 pb-12 pt-2">
        {error && <p role="alert" className="mb-4 rounded-2xl bg-amber-100 p-4 text-amber-950">{t[error]}</p>}
        {screen === 'home' && <HomeScreen go={go} onImage={onImage} onError={setError}/>}
        {screen === 'camera' && <CameraScreen onImage={onImage} onError={setError}/>}
        {screen === 'preview' && <PreviewScreen key={image} image={image} onRetake={() => go('camera')} onResult={r => { setResult(r); go('result') }} onError={setError}/>}
        {screen === 'result' && <ResultScreen image={image} result={result} onAgain={() => go('camera')}/>}
      </main>
      {!lang && <LanguagePicker/>}
    </div>
  )
}
