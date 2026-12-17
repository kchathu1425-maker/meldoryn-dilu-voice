import io
import os
import threading
import wave

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from piper import PiperVoice

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

CORS(app, resources={r"/api/*": {"origins": [
    "https://kchathu1425-maker.github.io",
    "http://localhost:5500",
    "http://127.0.0.1:5500",
]}})

limiter = Limiter(get_remote_address, app=app, default_limits=[], storage_uri="memory://")

MODEL_PATH = os.environ.get("DILU_MODEL_PATH", "/app/model/si_LK-dilu-medium.onnx")
CONFIG_PATH = os.environ.get("DILU_CONFIG_PATH", "/app/model/si_LK-dilu-medium.onnx.json")
_voice = None
_voice_lock = threading.Lock()

def get_voice():
    global _voice
    if _voice is None:
        with _voice_lock:
            if _voice is None:
                _voice = PiperVoice.load(MODEL_PATH, config_path=CONFIG_PATH)
    return _voice

@app.get("/")
def home():
    return jsonify({
        "service": "MELDORYN Dilu Sinhala Voice API",
        "status": "online",
        "endpoint": "POST /api/tts",
        "voice": "Dilu Sinhala"
    })

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.post("/api/tts")
@limiter.limit("5 per minute")
@limiter.limit("60 per day")
def text_to_speech():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Please provide non-empty text."}), 400
    if len(text) > 300:
        return jsonify({"error": "Maximum 300 characters per request."}), 400
    try:
        audio_buffer = io.BytesIO()
        with wave.open(audio_buffer, "wb") as wav_file:
            get_voice().synthesize_wav(text.strip(), wav_file)
        audio_buffer.seek(0)
        return send_file(audio_buffer, mimetype="audio/wav", as_attachment=False,
                         download_name="dilu-sinhala.wav")
    except Exception:
        app.logger.exception("Dilu synthesis failed")
        return jsonify({"error": "Voice generation failed. Please try again later."}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
