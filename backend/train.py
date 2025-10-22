import os
import random
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np


def generate_synthetic_data(n=1000, toxic_ratio=0.3, seed=42):
    random.seed(seed)
    np.random.seed(seed)
    safe_templates = [
        'I love this!',
        'Thank you for sharing.',
        'That is very helpful.'
    ]
    toxic_templates = [
        'You are terrible.',
        'This is the worst.',
        'I hate you.'
    ]
    texts = []
    labels = []
    for i in range(n):
        if random.random() < toxic_ratio:
            texts.append(random.choice(toxic_templates))
            labels.append(1)
        else:
            texts.append(random.choice(safe_templates))
            labels.append(0)
    return texts, labels


def train_and_save(model_path='model/joblib_model.pkl'):
    X, y = generate_synthetic_data(n=2000)
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('clf', LogisticRegression(max_iter=1000))
    ])
    pipeline.fit(X, y)
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(pipeline, model_path)
    print(f'Model saved to {model_path}')


if __name__ == '__main__':
    train_and_save()
