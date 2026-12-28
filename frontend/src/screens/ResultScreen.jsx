import { Info, ScanLine } from 'lucide-react'
import { useApp } from '../context/AppContext'

export default function ResultScreen({ image, result, onAgain }) {
  const { t } = useApp()
  const d = t.d?.[result.disease]

  const diseaseName = d?.name || result.disease
    .split('_')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ')

  const sections = ['symptoms', 'causes', 'prevention', 'manage']
  const hasDetails = d && sections.some(key => Array.isArray(d[key]))

  return (
    <article className="space-y-5 leading-relaxed">
      {result.isDemo && (
        <p role="status" className="flex gap-2 rounded-2xl bg-amber-100 p-4 text-amber-950">
          <Info className="shrink-0" />
          <span>{t.done} {t.demo}</span>
        </p>
      )}

      <img src={image} alt="Uploaded rice leaf" className="mx-auto max-h-80 rounded-3xl" />

      <div className="rounded-3xl bg-leaf p-5 dark:bg-moss">
        <p>{t.detected}</p>
        <h1 className="text-3xl font-extrabold leading-snug">{diseaseName}</h1>

        <div className="mt-3 flex justify-between font-semibold">
          <span>{t.confidence}</span>
          <span>{Number(result.confidence).toFixed(2)}%</span>
        </div>

        <progress
          value={result.confidence}
          max="100"
          aria-label={t.confidence}
          className="h-3 w-full accent-paddy"
        />
      </div>

      {result.decision === 'HUMAN_REVIEW' && (
        <div role="alert" className="rounded-2xl border border-amber-500 bg-amber-50 p-4 text-amber-950">
          <h2 className="font-bold">Human review recommended</h2>
          <p className="text-sm">
            The model confidence is below the configured 80% threshold.
            Please verify this prediction with an agricultural expert.
          </p>
        </div>
      )}

      {result.decision === 'AUTO_ACCEPT' && (
        <div className="rounded-2xl border border-green-600/30 bg-green-50 p-4 text-green-950">
          <p className="font-semibold">Prediction passed the confidence threshold.</p>
          <p className="text-sm">This is an AI prediction, not a confirmed agricultural diagnosis.</p>
        </div>
      )}

      {d?.about && (
        <section>
          <h2 className="text-xl font-semibold">{t.about}</h2>
          <p>{d.about}</p>
        </section>
      )}

      {hasDetails ? (
        sections.map(key => (
          Array.isArray(d[key]) && d[key].length > 0 && (
            <section key={key} className="border-t border-green-900/15 pt-4 dark:border-green-100/15">
              <h2 className="text-xl font-semibold">{t[key]}</h2>
              <ul className="mt-1 list-disc pl-5">
                {d[key].map((item, index) => <li key={index}>{item}</li>)}
              </ul>
            </section>
          )
        ))
      ) : (
        <section className="rounded-2xl border border-green-900/15 p-4 dark:border-green-100/15">
          <h2 className="font-semibold">Additional information</h2>
          <p>
            Detailed disease information is not yet available in this language.
            Please consult a local agricultural officer before choosing a treatment.
          </p>
        </section>
      )}

      <button className="btn primary w-full" onClick={onAgain}>
        <ScanLine />{t.again}
      </button>
    </article>
  )
}
