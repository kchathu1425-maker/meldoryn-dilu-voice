# MELDORYN Dilu Sinhala Voice API

A Flask API that runs the open-source Dilu Sinhala Piper ONNX voice.

## Deploy

1. Upload these files to the root of the GitHub repository.
2. In Render, open **Blueprints** and choose **New Blueprint Instance**.
3. Select `meldoryn-dilu-voice`.
4. Confirm the plan is **Free** before applying. Stop if a payment method or paid plan is requested.

The first build downloads the Dilu ONNX model (about 61 MB). Render Free services can sleep and restart. Its 512 MB memory limit may be insufficient, so deployment and synthesis are experimental, not guaranteed.

## API

- `GET /` — service information
- `GET /health` — health check
- `POST /api/tts` — returns WAV audio

Send JSON: `{"text":"ආයුබෝවන්, මම ඩිලු."}`

Text is limited to 300 characters and basic per-IP rate limits are enabled. CORS allows the existing GitHub Pages origin.

## Model

Model: `chaturadilan/dilu-tts`  
License: MIT, subject to the model card.  
This is a single-speaker Sinhala voice and returns WAV, not MP3.
