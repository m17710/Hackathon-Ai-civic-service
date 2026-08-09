from pathlib import Path
import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "cleaned_complaints.csv"
MODEL_PATH = Path(__file__).resolve().parents[0] / "models" / "priority_model.pkl"
VEC_PATH = Path(__file__).resolve().parents[0] / "models" / "priority_vectorizer.pkl"


def train_priority_model():
    df = pd.read_csv(DATA_PATH)
    X = df["description"]
    y = df["priority"]

    pipe = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("clf", LogisticRegression(max_iter=1000)),
    ])
    pipe.fit(X, y)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(pipe.named_steps["clf"], f)
    with open(VEC_PATH, "wb") as f:
        pickle.dump(pipe.named_steps["tfidf"], f)

    return pipe


if __name__ == "__main__":
    train_priority_model()
