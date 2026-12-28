import { Home, ScanLine, Sun, Moon, Sprout, Languages } from 'lucide-react'
import { useApp, languageNames } from '../context/AppContext'
export default function Header({ go }) {
  const { t, lang, chooseLang, theme, toggleTheme } = useApp()
  const item = 'flex items-center gap-1 rounded-xl p-2 hover:bg-leaf dark:hover:bg-moss'
  return (
    <header className="mx-auto flex max-w-3xl flex-wrap items-center justify-between gap-2 p-4">
      <button onClick={() => go('home')} className="flex items-center gap-2 text-xl font-extrabold"><Sprout className="text-paddy dark:text-green-400" />RiceCare AI</button>
      <nav className="flex items-center gap-1 text-sm">
        <button className={item} onClick={() => go('home')} aria-label={t.home}><Home size={20}/><span className="hidden sm:inline">{t.home}</span></button>
        <button className={item} onClick={() => go('camera')} aria-label={t.scanNav}><ScanLine size={20}/><span className="hidden sm:inline">{t.scanNav}</span></button>
        <label className={item}><Languages size={20}/>
          <select aria-label={t.lang} value={lang || 'en'} onChange={e => chooseLang(e.target.value)} className="rounded-lg bg-white p-1 dark:bg-moss">
            {Object.entries(languageNames).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
          </select>
        </label>
        <button className={item} onClick={toggleTheme} aria-label={t.theme}>{theme === 'dark' ? <Sun size={20}/> : <Moon size={20}/>}</button>
      </nav>
    </header>
  )
}
