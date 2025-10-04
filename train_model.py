# train_model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

DATA_PATH = "data/intents.csv"
MODEL_PATH = "models/intent_clf.joblib"

os.makedirs("models", exist_ok=True)

def load_data():
    df = pd.read_csv(DATA_PATH)
    # simple clean
    df = df.dropna(subset=["text", "intent", "response"])
    return df

def train():
    df = load_data()
    X = df["text"].values
    y = df["intent"].values

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.15, random_state=42)

    # Pipeline: TF-IDF -> Logistic Regression
    pipe = make_pipeline(
        TfidfVectorizer(ngram_range=(1,2), max_df=0.9),
        LogisticRegression(max_iter=1000)
    )

    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    print(classification_report(y_test, y_pred))

    # Save pipeline + responses mapping
    responses = dict(zip(df["intent"], df["response"]))  # last occ wins; expand later to list
    joblib.dump({"pipeline": pipe, "responses": responses}, MODEL_PATH)
    print("Model saved to", MODEL_PATH)

if __name__ == "__main__":
    train()
