import { createContext, useContext, useEffect, useState } from 'react'
import en from '../i18n/en'; import te from '../i18n/te'; import hi from '../i18n/hi'
import ta from '../i18n/ta'; import kn from '../i18n/kn'; import ml from '../i18n/ml'
export const dictionaries = { en, te, hi, ta, kn, ml }
export const languageNames = { en:'English', te:'తెలుగు', hi:'हिन्दी', ta:'தமிழ்', kn:'ಕನ್ನಡ', ml:'മലയാളം' }
const read = k => { try { return localStorage.getItem(k) } catch { return null } }
const save = (k, v) => { try { localStorage.setItem(k, v) } catch { /* storage blocked */ } }
const Ctx = createContext()
export const useApp = () => useContext(Ctx)
export function AppProvider({ children }) {
  const [lang, setLang] = useState(() => dictionaries[read('lang')] ? read('lang') : null)
  const [theme, setTheme] = useState(() => read('theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'))
  const t = dictionaries[lang || 'en']
  useEffect(() => { document.documentElement.lang = lang || 'en' }, [lang])
  useEffect(() => { document.documentElement.classList.toggle('dark', theme === 'dark'); document.documentElement.style.colorScheme = theme }, [theme])
  const chooseLang = l => { setLang(l); save('lang', l) }
  const toggleTheme = () => { const n = theme === 'dark' ? 'light' : 'dark'; setTheme(n); save('theme', n) }
  return <Ctx.Provider value={{ t, lang, chooseLang, theme, toggleTheme }}>{children}</Ctx.Provider>
}
