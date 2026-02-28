import huggingface_hub
import os

model_id = "Qwen/Qwen1.5-0.5B-Chat-GGUF"
filename = "qwen1_5-0_5b-chat-q2_k.gguf"
local_dir = "/Users/nicolasraoul/lab/mistral-llama.android"

huggingface_hub.hf_hub_download(
    repo_id=model_id,
    filename=filename,
    local_dir=local_dir
)
