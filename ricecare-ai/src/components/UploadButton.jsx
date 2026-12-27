import { Upload } from 'lucide-react'
import { useRef } from 'react'
import { useApp } from '../context/AppContext'
export default function UploadButton({ onImage, onError }) {
  const { t } = useApp(), ref = useRef()
  const pick = e => {
    const file = e.target.files[0]; e.target.value = ''
    if (!file) return
    const reader = new FileReader()
    reader.onerror = () => onError('eFile')
    reader.onload = () => { const img = new Image(); img.onload = () => onImage(reader.result); img.onerror = () => onError('eFile'); img.src = reader.result }
    reader.readAsDataURL(file)
  }
  return (<>
    <button className="btn secondary" onClick={() => ref.current.click()}><Upload size={20}/>{t.upload}</button>
    <input ref={ref} type="file" accept="image/*" hidden onChange={pick}/>
  </>)
}
