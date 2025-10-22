from flask import Flask, request, jsonify
import joblib
import os
from model.model_service import ModelService
from dp.dp_utils import apply_dp_to_prediction
from train import train_and_save
import os

app = Flask(__name__)

# Load model on startup
MODEL_PATH = os.environ.get('MODEL_PATH', 'model/joblib_model.pkl')
if not os.path.exists(MODEL_PATH):
    # train a small synthetic model for demo/testing
    train_and_save(model_path=MODEL_PATH)

model_service = ModelService(MODEL_PATH)


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json() or {}
    text = data.get('text', '')
    epsilon = data.get('epsilon', 1.0)
    if not isinstance(text, str):
        return jsonify({'error': 'text must be a string'}), 400

    # Get raw prediction
    pred, score = model_service.predict(text)

    # Apply DP mechanisms (placeholder)
    try:
        pred_dp, score_dp = apply_dp_to_prediction(pred, score, epsilon=float(epsilon))
    except Exception:
        pred_dp, score_dp = apply_dp_to_prediction(pred, score)

    explanations = model_service.explain(text)

    return jsonify({'prediction': pred_dp, 'score': float(score_dp), 'explanations': explanations})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
