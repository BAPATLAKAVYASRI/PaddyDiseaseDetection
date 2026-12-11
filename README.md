# EnLiSA — Ensemble Learning for Paddy Leaf Disease Detection

A final-year B.Tech research and full-stack application for automated classification of rice (paddy) leaf diseases using the **Paddy Doctor** dataset.

EnLiSA combines two complementary deep learning architectures:
1. **LiSA-MobileNetV2** — a lightweight MobileNetV2 variant incorporating Swish activation and Squeeze-and-Excitation (SE) channel attention.
2. **EfficientNet-B0** — a compound-scaled convolutional backbone trained via transfer learning and fine-tuning.
3. **EnLiSA Ensemble** — a calibrated ensemble fusion mechanism combining both models' predictions, paired with **Grad-CAM** visual explainability.

---

## Project Status

- [x] **Phase 0:** Repository inspection, configuration structure, and backend/ML boilerplate
- [ ] **Phase 1:** Dataset acquisition, validation, stratified splitting, and preprocessing
- [ ] **Phase 2:** LiSA-MobileNetV2 implementation and evaluation
- [ ] **Phase 3:** EfficientNet-B0 implementation and evaluation
- [ ] **Phase 4:** EnLiSA ensemble implementation and evaluation
- [ ] **Phase 5:** Grad-CAM explainability and comparative analysis
- [ ] **Phase 6:** FastAPI backend
- [ ] **Phase 7:** React + Vite frontend
- [ ] **Phase 8:** Integration, testing, and debugging
- [ ] **Phase 9:** Documentation, deployment prep, and final academic presentation

---

## Repository Structure

```text
PaddyDiseaseDetection/
├── .gitignore                  # Root ignore rules (.venv, node_modules, raw datasets, secrets)
├── README.md                   # Project overview, setup, and phase roadmap
├── backend/                    # Python FastAPI inference service
│   ├── app/                    # Application package (config, routers, schemas, services)
│   ├── tests/                  # Pytest unit and API tests
│   ├── .env.example            # Environment variable template
│   └── requirements.txt        # Backend Python dependencies
├── frontend/                   # React 19 + Vite 8 web application
├── ml-model/                   # Research, training, evaluation, and explainability code
│   ├── configs/                # Central JSON config & Python loader for reproducibility
│   ├── dataset/                # Raw dataset placeholder, stratified splits, preprocessing
│   ├── lisa_mobilenetv2/       # LiSA-MobileNetV2 model definition & training notebooks
│   ├── efficientnet_b0/        # EfficientNet-B0 model definition & training notebooks
│   ├── ensemble/               # Ensemble calibration & fusion logic
│   ├── explainability/         # Grad-CAM implementation & visual verification
│   ├── artifacts/              # Exported model weights & ensemble_config.json
│   └── results/                # Confusion matrices, training graphs, and metric tables
└── docs/                       # Academic reports, base paper, literature review, viva slides
```

---

## Environment & Compatibility Requirements

> **Important:** TensorFlow 2.x official Windows packages require **Python 3.10 – 3.12**.  
> If your local virtual environment uses Python 3.14+, recreate `backend/.venv` using **Python 3.11** (recommended) before installing ML/backend dependencies.

### Prerequisites
- **Python:** 3.11.x (recommended) or 3.12.x
- **Node.js:** >= 20.x (tested with v22.17.0 and npm 10.9.2)
- **GPU Training:** Recommended via Google Colab or Kaggle Notebooks (T4/P100 GPU) if no local NVIDIA CUDA GPU is available.

---

## Quick Start (After Dependencies Are Installed)

### 1. Backend Setup (Python 3.11)
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Frontend Setup
```powershell
cd frontend
npm install
npm run dev
```

### 3. ML Research Environment (Local or Colab/Kaggle)
```powershell
pip install -r ml-model/requirements-ml.txt
```
