"""Train, evaluate and save the model:  python train_model.py"""
import csv, json, os, joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from config import DATA_PATH, MODEL_PATH, METRICS_PATH, CATEGORIES
from classifier import clean

def train():
    with open(DATA_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    X, y = [r["description"] for r in rows], [r["category"] for r in rows]
    model = Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=clean, stop_words="english", ngram_range=(1, 2), sublinear_tf=True)),
        ("clf", LogisticRegression(C=10, max_iter=1000))])
    # Cross-validation: every row is predicted by a model that never saw it
    pred = cross_val_predict(model, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=42))
    report = classification_report(y, pred, labels=CATEGORIES, output_dict=True, zero_division=0)
    metrics = {"samples": len(y), "accuracy": accuracy_score(y, pred),
               "report": {c: report[c] for c in CATEGORIES},
               "matrix": confusion_matrix(y, pred, labels=CATEGORIES).tolist()}
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model.fit(X, y), MODEL_PATH)
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=2)
    print(classification_report(y, pred, zero_division=0))
    print("Confusion matrix:", metrics["matrix"])

if __name__ == "__main__":
    train()
