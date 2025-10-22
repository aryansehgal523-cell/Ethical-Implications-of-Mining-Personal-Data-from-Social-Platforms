# Ethical Implications of Mining Personal Data from Social Platforms

A privacy-aware text moderation system demonstrating the use of machine learning with differential privacy to classify social media messages as Safe or Toxic.

## 🎯 Project Overview

This project showcases:
- **Text Moderation AI**: Binary classifier (Safe/Toxic) using scikit-learn with TF-IDF features
- **Privacy by Design**: Differential privacy mechanisms to protect user data
- **Explainability**: Feature-level explanations showing which tokens contributed to predictions
- **Modern Architecture**: Flask backend + React frontend with containerization support
- **Production Ready**: Docker, Kubernetes, CI/CD with GitHub Actions

## 🏗️ Architecture

```
├── backend/              # Python Flask API
│   ├── app.py           # Main Flask application
│   ├── train.py         # Model training script
│   ├── model/           # Model service & utilities
│   ├── dp/              # Differential privacy utilities
│   ├── tests/           # pytest unit tests
│   └── Dockerfile       # Backend container
├── frontend/            # React Web UI
│   ├── src/            # React components
│   ├── public/         # Static assets
│   └── Dockerfile      # Frontend container
├── k8s/                # Kubernetes manifests
├── .github/workflows/  # CI/CD pipelines
└── docker-compose.yml  # Local development setup
```

## ✨ Features

### Backend (Python/Flask)
- **POST /predict**: Accepts text and epsilon parameter, returns prediction + score + explanations
- **Auto-training**: Generates and trains on synthetic data if model doesn't exist
- **Differential Privacy**: Laplace mechanism with configurable epsilon
- **Model Explainability**: Returns top contributing tokens (TF-IDF × coefficients)
- **Unit Tests**: pytest coverage for training, API, and DP utilities

### Frontend (React)
- **Professional UI**: Centered card layout with modern styling
- **Text Presets**: Quick-test with Friendly, Neutral, and Toxic examples
- **Privacy Control**: Epsilon slider to adjust DP noise level (0.1 - 5.0)
- **Real-time Results**: Color-coded prediction cards (green=Safe, red=Toxic)
- **Explanations Visualization**: Displays top tokens contributing to classification

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (optional)

### Local Development

#### Backend
```powershell
cd backend
python -m pip install -r requirements.txt
python train.py          # Train model (optional, auto-trains on first run)
python app.py           # Start Flask dev server on :5000
```

#### Frontend
```powershell
cd frontend
npm install
npm start               # Start React dev server on :3000
```

Visit **http://localhost:3000** to use the application.

### Docker Compose
```powershell
docker-compose up --build
```
- Frontend: http://localhost:3000
- Backend: http://localhost:5000

### Run Tests
```powershell
cd backend
python -m pytest -q
```

## 📊 ML Model

**Architecture**: Scikit-learn Pipeline
- TF-IDF Vectorizer (text → sparse features)
- Logistic Regression classifier

**Training Data**: Synthetic dataset (2000 samples)
- Safe examples: "I love this!", "Thank you for sharing."
- Toxic examples: "You are terrible.", "This is the worst."

**Note**: This is a demonstration model trained on synthetic data. For production use:
1. Train on real, ethically-sourced datasets
2. Implement proper data governance and consent
3. Conduct bias audits and fairness evaluations
4. Use production-grade DP training (e.g., DP-SGD)

## 🔒 Privacy & Ethics

### Differential Privacy
The system applies Laplace noise to prediction scores based on epsilon:
- **Low epsilon (0.1)**: More privacy, more noise
- **High epsilon (5.0)**: Less privacy, less noise

This is a **demonstration** of DP principles. Production systems require:
- Proper privacy budget accounting across queries
- DP-aware training algorithms
- Privacy audits and formal verification

### Ethical Considerations
⚠️ **Important**: This project addresses ethical implications of mining social data:

1. **Consent**: Real deployments must obtain informed consent
2. **Bias**: Models can amplify biases; regular audits required
3. **Transparency**: Users should know when AI moderates content
4. **Accountability**: Human review processes for appeals
5. **Data Minimization**: Collect only necessary data
6. **Right to Explanation**: Users deserve to understand decisions

## 🐳 Deployment

### Kubernetes
```bash
kubectl apply -f k8s/
```

Manifests include:
- Backend Deployment + Service (ClusterIP)
- Frontend Deployment + Service (LoadBalancer)

### CI/CD
GitHub Actions workflow runs on push/PR:
- Backend: pytest unit tests
- Frontend: npm build validation

## 📝 API Documentation

### POST /predict

**Request**:
```json
{
  "text": "Your message here",
  "epsilon": 1.0  // Optional, default 1.0
}
```

**Response**:
```json
{
  "prediction": 0,  // 0=Safe, 1=Toxic
  "score": 0.123,   // Probability of toxic (0-1)
  "explanations": [
    {"token": "word", "contribution": 0.45},
    ...
  ]
}
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python 3.11, Flask, Scikit-learn |
| Frontend | React 18, JavaScript |
| Privacy | Differential Privacy (diffprivlib fallback) |
| Testing | pytest |
| Containerization | Docker, Docker Compose |
| Orchestration | Kubernetes |
| CI/CD | GitHub Actions |

## 📖 Future Enhancements

- [ ] Integrate real toxicity datasets (e.g., Jigsaw)
- [ ] Implement DP-SGD for privacy-preserving training
- [ ] Add user authentication and rate limiting
- [ ] Multi-language support
- [ ] A/B testing framework for model versions
- [ ] Privacy budget dashboard
- [ ] Helm charts for production K8s deployment

## 📜 License

This is an educational project demonstrating privacy-aware ML systems. Please review ethical guidelines before adapting for production use.

## 🤝 Contributing

This project demonstrates ethical considerations in data mining. Contributions that enhance privacy, fairness, or explainability are welcome.

---

**Disclaimer**: This is a demonstration project for educational purposes. Do not deploy in production without proper privacy review, bias audits, and compliance with applicable regulations (GDPR, CCPA, etc.).
