from pathlib import Path
from huggingface_hub import hf_hub_download

model_dir = Path("/app/model")
model_dir.mkdir(parents=True, exist_ok=True)

for filename in [
    "onnx/si_LK-dilu-medium.onnx",
    "onnx/si_LK-dilu-medium.onnx.json",
]:
    downloaded = hf_hub_download(
        repo_id="chaturadilan/dilu-tts",
        filename=filename,
        local_dir="/tmp/dilu-download",
    )
    target = model_dir / Path(filename).name
    target.write_bytes(Path(downloaded).read_bytes())
    print(f"Downloaded {filename} -> {target}")
