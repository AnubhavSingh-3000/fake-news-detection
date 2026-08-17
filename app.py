from flask import Flask, render_template, request
from src.predict import predict, load_model

app = Flask(__name__)

model = load_model()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict_news():
    text = request.form["news"]

    if not text.strip():
        return render_template(
            "index.html",
            error="Please enter some news text."
        )

    result = predict(text, model)

    return render_template(
        "index.html",
        text=text,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)