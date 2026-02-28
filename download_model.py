import os
from huggingface_hub import snapshot_download

model_id = "andrijdavid/Voxtral-Mini-4B-Realtime-2602-GGUF"
local_dir = "/Users/nicolasraoul/lab/mistral-llama.android/Voxtral-Mini-4B-Realtime-2602-GGUF"

print(f"Downloading {model_id} to {local_dir}...")
snapshot_download(
    repo_id=model_id,
    local_dir=local_dir,
    local_dir_use_symlinks=False,
    resume_download=True
)
print("Download complete.")
