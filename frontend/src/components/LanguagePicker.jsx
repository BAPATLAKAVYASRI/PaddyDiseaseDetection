import { useApp, languageNames, dictionaries } from '../context/AppContext'
export default function LanguagePicker() {
  const { chooseLang } = useApp()
  return (
    <div role="dialog" aria-modal="true" className="fixed inset-0 z-50 grid place-items-center overflow-auto bg-black/60 p-4">
      <div className="w-full max-w-sm rounded-3xl bg-white p-6 text-center dark:bg-night">
        <h2 className="mb-4 text-lg font-semibold">{dictionaries.en.choose}</h2>
        <div className="grid grid-cols-2 gap-3">
          {Object.entries(languageNames).map(([k, v]) => <button key={k} lang={k} className="btn secondary" onClick={() => chooseLang(k)}>{v}</button>)}
        </div>
      </div>
    </div>
  )
}
