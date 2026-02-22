from flask import Flask, request, jsonify
import os
import joblib

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ✅ CAMBIA estos nombres a los que tengas realmente
MODEL_FILE = "modelo_sentiment_ensemble.joblib"   # o "modelo_sentiment.pkl"
VECT_FILE  = "vectorizer.pkl"

MODEL_PATH = os.path.join(BASE_DIR, MODEL_FILE)
VECT_PATH  = os.path.join(BASE_DIR, VECT_FILE)

# Carga al iniciar
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECT_PATH)

@app.get("/health")
def health():
    return jsonify(
        status="ok",
        model_path=MODEL_PATH,
        model_exists=os.path.exists(MODEL_PATH),
        vectorizer_path=VECT_PATH,
        vectorizer_exists=os.path.exists(VECT_PATH),
        model_type=str(type(model)),
        vectorizer_type=str(type(vectorizer)),
    )

@app.post("/predice")
def predice():
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify(error="JSON inválido. Usa Content-Type: application/json"), 400

        # ✅ Acepta varios nombres posibles
        text = data.get("text") or data.get("tweet") or data.get("mensaje")

        # ✅ Validación de string
        if not text or not isinstance(text, str):
            return jsonify(error="Debes enviar un texto (string) en 'text', 'tweet' o 'mensaje'"), 400

        X = vectorizer.transform([text])  # texto -> features numéricas
        pred = model.predict(X)[0]        # puede ser 'Positive' / 'Negative'

        return jsonify(text=text, prediccion=str(pred))

    except Exception as e:
        return jsonify(error=str(e), tipo=str(type(e))), 500
    
if __name__ == "__main__":
    app.run(debug=True, port=8000)
    
