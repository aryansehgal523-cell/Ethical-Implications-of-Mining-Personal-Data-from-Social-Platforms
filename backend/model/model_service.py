import os
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np


class ModelService:
    def __init__(self, model_path='model/joblib_model.pkl'):
        self.model_path = model_path
        self.model = None
        if os.path.exists(self.model_path):
            self.load()

    def load(self):
        self.model = joblib.load(self.model_path)

    def predict(self, text):
        if self.model is None:
            raise RuntimeError('Model not loaded')
        proba = self.model.predict_proba([text])[0]
        # assume class 1 = toxic
        score = float(proba[1])
        pred = int(self.model.predict([text])[0])
        return pred, score

    def explain(self, text, top_k=5):
        """Return simple feature-level explanations: top tf-idf tokens contributing to prediction.

        This extracts token scores using the pipeline TF-IDF vectorizer and logistic coef.
        """
        if self.model is None:
            raise RuntimeError('Model not loaded')
        # locate steps
        tfidf = None
        clf = None
        for name, step in self.model.steps:
            if name == 'tfidf':
                tfidf = step
            if name == 'clf':
                clf = step
        if tfidf is None or clf is None:
            return []

        X_vec = tfidf.transform([text])
        feature_names = tfidf.get_feature_names_out()
        coefs = clf.coef_[0] if hasattr(clf, 'coef_') else None
        if coefs is None:
            return []

        # compute contribution per token: tfidf_value * coef
        import numpy as np
        vec = X_vec.toarray()[0]
        contributions = []
        for idx, val in enumerate(vec):
            if val <= 0:
                continue
            contributions.append((feature_names[idx], float(val * coefs[idx])))
        contributions.sort(key=lambda x: abs(x[1]), reverse=True)
        return [{'token': t, 'contribution': c} for t, c in contributions[:top_k]]

