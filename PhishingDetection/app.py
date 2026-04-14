from flask import Flask, render_template, request
import joblib
import pandas as pd
import re
import webbrowser

app = Flask(__name__)

print("Loading model...")
model = joblib.load("model.pkl")
print("Model loaded successfully")


def extract_features(url):

    url_length = len(url)
    https = 1 if "https" in url else 0
    dot_count = url.count(".")
    has_at = 1 if "@" in url else 0
    has_dash = 1 if "-" in url else 0
    subdomains = url.count(".") - 1
    has_ip = 1 if re.search(r"\d+\.\d+\.\d+\.\d+", url) else 0
    has_login = 1 if "login" in url else 0
    has_verify = 1 if "verify" in url else 0
    has_bank = 1 if "bank" in url else 0

    return [
        url_length,
        https,
        dot_count,
        has_at,
        has_dash,
        subdomains,
        has_ip,
        has_login,
        has_verify,
        has_bank
    ]


@app.route("/", methods=["GET","POST"])
def home():

    result=""

    if request.method=="POST":

        url = request.form["url"]

        features = extract_features(url)

        features_df = pd.DataFrame([features],columns=[
        "url_length","https","dot_count","has_at","has_dash",
        "subdomains","has_ip","has_login","has_verify","has_bank"
        ])

        prediction = model.predict(features_df)

        if prediction[0]==1:
            result="✅ Legitimate Website"
        else:
            result="⚠️ Phishing Website"

    return render_template("index.html",result=result)


if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000/")
    app.run(debug=True)