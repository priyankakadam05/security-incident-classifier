"""ML prediction (TF-IDF + Logistic Regression) plus separate rule-based indicators."""
import os, re, joblib
from config import MODEL_PATH, MIN_SCORE

# Rule-based: used ONLY for indicators and severity, never to pick the category.
INDICATORS = ["link", "email", "password", "verify", "urgent", "otp", "bank", "fake", "encrypt", "ransom",
              "trojan", "virus", "malware", "download", "executable", "infected", "spyware", "keylog",
              "unknown", "stolen", "credential", "login", "logged", "admin", "without permission", "failed"]
HIGH = ["encrypt", "ransom", "stolen", "admin", "database", "keylog", "entered", "typed", "confidential", "spreading", "backdoor"]
LOW = ["blocked", "quarantined", "not click", "did not", "was reported", "prevented"]
_model = None

def clean(text):
    return re.sub(r"[^a-z0-9 ]+", " ", text.lower())

def load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            from train_model import train
            train()
        _model = joblib.load(MODEL_PATH)
    return _model

def analyze(text):
    model = load_model()
    vec, clf = model.named_steps["tfidf"], model.named_steps["clf"]
    x = vec.transform([text])
    probs = clf.predict_proba(x)[0]
    best = probs.argmax()
    score = float(probs[best])
    # Words that pushed the model towards its top class (TF-IDF value x learned weight)
    weights = x.toarray()[0] * clf.coef_[best]
    names = vec.get_feature_names_out()
    terms = [names[i] for i in weights.argsort()[::-1][:5] if weights[i] > 0]
    certain = score >= MIN_SCORE and len(terms) >= 2
    category = str(clf.classes_[best]) if certain else "Uncertain"
    low = text.lower()
    found = [k for k in INDICATORS if re.search(r"\b" + k, low)]
    if any(k in low for k in LOW):
        severity = "Low"
    else:
        severity = "High" if any(k in low for k in HIGH) else "Medium"
    if certain:
        why = f"The model associates these words from your text with {category}: {', '.join(terms)}."
    else:
        why = "The model has too little evidence to choose a category reliably. Treat this as unclassified."
    return {"category": category, "score": round(score * 100, 1), "severity": severity,
            "explanation": why, "indicators": ", ".join(found),
            "scores": ", ".join(f"{c}: {p*100:.1f}%" for c, p in zip(clf.classes_, probs))}
