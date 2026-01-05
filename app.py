from fastapi import FastAPI
from pydantic import BaseModel, conint
import joblib
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Body Phenotype Scoring API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("phenotype_model.pkl")
encoder = joblib.load("label_encoder.pkl")

# ---------- Input Schema ----------
class PhenotypeInput(BaseModel):
    q1: conint(ge=1, le=5)
    q2: conint(ge=1, le=5)
    q3: conint(ge=1, le=5)
    q4: conint(ge=1, le=5)
    q5: conint(ge=1, le=5)
    q6: conint(ge=1, le=5)
    q7: conint(ge=1, le=5)
    q8: conint(ge=1, le=5)
    q9: conint(ge=1, le=5)
    q10: conint(ge=1, le=5)
    q11: conint(ge=1, le=5)
    q12: conint(ge=1, le=5)
    q13: conint(ge=1, le=5)
    q14: conint(ge=1, le=5)
    q15: conint(ge=1, le=5)

# ---------- API ----------
@app.post("/score")
def score_phenotype(data: PhenotypeInput):
    values = np.array([list(data.dict().values())])

    probs = model.predict_proba(values)[0]
    pred = model.predict(values)[0]

    return {
        "phenotype": encoder.inverse_transform([pred])[0],
        "confidence": round(float(max(probs)), 3),
        "all_scores": {
            encoder.classes_[i]: round(float(probs[i]), 3)
            for i in range(len(probs))
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)