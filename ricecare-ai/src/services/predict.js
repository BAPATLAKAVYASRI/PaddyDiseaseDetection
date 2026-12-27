const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

export async function predict(imageDataUrl) {
  if (!imageDataUrl) {
    throw new Error('No image was selected.')
  }

  const imageBlob = await fetch(imageDataUrl).then(response => {
    if (!response.ok) throw new Error('Could not read the selected image.')
    return response.blob()
  })

  const formData = new FormData()
  formData.append('file', imageBlob, 'rice-leaf.jpg')

  const response = await fetch(`${API_BASE}/api/predict`, {
    method: 'POST',
    body: formData,
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    throw new Error(data.detail || 'Prediction failed. Please try again.')
  }

  if (
    !data.disease ||
    typeof data.confidence !== 'number' ||
    !['AUTO_ACCEPT', 'HUMAN_REVIEW'].includes(data.decision)
  ) {
    throw new Error('The backend returned an invalid prediction.')
  }

  return {
    disease: data.disease,
    confidence: Number((data.confidence * 100).toFixed(2)),
    decision: data.decision,
    isDemo: false,
  }
}
