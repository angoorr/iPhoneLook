# Exact RunPod settings

| Field | Value |
|---|---|
| Pod | Linux AMD64 Secure Cloud GPU Pod, one RTX 4090 as the starting point. CUDA 13-compatible host driver. Prefer 64 GB host RAM when using SeedVR2. Actual resolution and memory limits require a GPU run. |
| Container image | Immutable `ghcr.io/<owner>/krea2-iphone-wan21@sha256:…` in the publish job summary. |
| Registry credentials | GHCR read credentials if private. |
| Start command | Leave blank. |
| Container disk | 85 GB for the six default weights. Use 95 GB with all ten optional style LoRAs. Add reserve for unusually large characters or many outputs. |
| Network volume / volume disk | None / 0 GB. |
| HTTP ports | 8188 ComfyUI and 8888 JupyterLab. |
| TCP, SSH, UDP | Leave blank or off. |

| Environment key | Value |
|---|---|
| `JUPYTER_PASSWORD` | Required secret, e.g. `{{ RUNPOD_SECRET_JupyterPassword }}`. Jupyter uses this as its login token. |
| `COMFYUI_PASSWORD` | Separate URL-safe secret, e.g. `{{ RUNPOD_SECRET_ComfyPassword }}`. Username is `admin`. |
| `COMFYUI_PUBLIC` | Leave blank for password protection. Set `1` for public ComfyUI if desired, which grants interface and API access to anyone with the proxy URL. |
| `CIVITAI_TOKEN` | Optional secret, e.g. `{{ RUNPOD_SECRET_CivitaiAPI }}`. Enables ten style files. Repository access to each selected file is required. |
| `CHARACTER_LORA_URL` | Optional direct URL ending in /resolve/main/filename.safetensors or a pinned revision. |
| `HF_TOKEN` | Optional Hugging Face read secret for a private character, e.g. `{{ RUNPOD_SECRET_HuggingFaceRead }}`. |
| `CHARACTER_LORA_FILENAME` | Usually blank. Optional basename for the additional character. |
| `CHARACTER_LORA_SHA256` | Usually blank for Hugging Face with Hub identity metadata. Required for a different storage provider. |
| `MODEL_DOWNLOAD_WORKERS` | Leave blank for one job per enabled file. Six without optional assets, sixteen with styles, plus one for a character. |
| `MODEL_STREAMS_PER_LARGE_FILE` | Leave blank for automatic ranges, with two for >400 MB up to 1 GB, three up to 8 GB and four above 8 GB. This variable can cap the count down to two on large files. |
| `MODEL_MAX_CONNECTIONS` and `MODEL_MAX_CONNECTIONS_PER_ORIGIN` | Leave blank for the 32-connection defaults. |
| `MODEL_TRANSFER_TIMEOUT` | Leave blank for the 3,600-second installer recovery deadline. Deployment target remains 600 seconds. |

Disk planning in decimal GB. Six default files total 26.59 GB, plus up to
26.53 GB of assembly scratch, about 15 GB expanded software and 8 GB
output/cache, giving about 76.12 GB before reserve. With all styles, final
weights are 30.59 GB and scratch 29.65 GB, giving about 83.24 GB before reserve.
Add up to 0.91 GB peak for a 457 MB character.

For a 600-second goal, budgeting 180 seconds for scheduling/pull/extract,
360 seconds for transfers overlapping startup, and 60 seconds for verification
and real proxy access needs about 73.9 MB/s aggregate for the default weights
or 85.0 MB/s with the styles. Slowest large parts, host storage and registry
pull variability can raise that requirement. These are planning figures.

Optional GitHub Actions variables include `IPHONE_KOO_BASELINE_IMAGE`
for comparing layer digests, and `DOCKERHUB_IMAGE` with Actions secrets
`DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` to mirror the published digest.
