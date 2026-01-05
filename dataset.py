import random
import pandas as pd

NUM_ROWS = 1200  # change if needed

questions = [f"q{i}" for i in range(1, 16)]

phenotype_profiles = {
    "Ectomorph": {
        "high": ["q1","q2","q3","q12","q13"],
        "low":  ["q7","q8","q9","q11","q15"]
    },
    "Mesomorph": {
        "high": ["q4","q5","q6","q14"],
        "low":  ["q3","q9"]
    },
    "Endomorph": {
        "high": ["q7","q8","q9","q10","q11","q15"],
        "low":  ["q1","q2","q12","q13"]
    },
    "Ecto-Meso": {
        "high": ["q1","q4","q12","q13","q14"],
        "low":  ["q8","q9"]
    },
    "Meso-Endo": {
        "high": ["q4","q7","q8","q10","q14","q15"],
        "low":  ["q12"]
    }
}

def biased_score(high=False, low=False):
    if high:
        return random.randint(4,5)
    if low:
        return random.randint(1,2)
    return random.randint(2,4)

data = []

for pid in range(1, NUM_ROWS + 1):
    phenotype = random.choice(list(phenotype_profiles.keys()))
    profile = phenotype_profiles[phenotype]

    row = {"person_id": pid}

    for q in questions:
        row[q] = biased_score(
            high=q in profile["high"],
            low=q in profile["low"]
        )

    row["phenotype_label"] = phenotype
    data.append(row)

df = pd.DataFrame(data)
df.to_csv("body_phenotype_dataset.csv", index=False)

print(df.head())
print(df["phenotype_label"].value_counts())
