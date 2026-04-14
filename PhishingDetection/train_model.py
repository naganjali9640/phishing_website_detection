import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Example training data
data = {
    "url_length":[20,75,18,90,25,80],
    "https":[1,0,1,0,1,0],
    "dot_count":[2,5,2,6,2,5],
    "has_at":[0,1,0,1,0,1],
    "has_dash":[0,1,0,1,0,1],
    "subdomains":[1,3,1,4,1,3],
    "has_ip":[0,1,0,1,0,1],
    "has_login":[0,1,0,1,0,1],
    "has_verify":[0,1,0,1,0,1],
    "has_bank":[0,1,0,1,0,1],
    "label":[1,0,1,0,1,0]
}

df = pd.DataFrame(data)

X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier()
model.fit(X,y)

joblib.dump(model,"model.pkl")

print("Model trained and saved as model.pkl")