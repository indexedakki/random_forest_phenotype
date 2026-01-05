import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("body_phenotype_dataset.csv")

X = df[[f"q{i}" for i in range(1,16)]]
y = df["phenotype_label"]

le = LabelEncoder()
y_enc = le.fit_transform(y)

rf = RandomForestClassifier(
    n_estimators=300,
    max_depth=8,
    random_state=42
)
rf.fit(X, y_enc)

joblib.dump(rf, "phenotype_model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("Model & encoder saved")
