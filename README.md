# Krea2 iPhone WAN 2.1 RunPod

Open **Original** in ComfyUI for the main KoO workflow. Open **Baseline** for
the supplied dependency-light graph. The ZIP keeps both JSON files byte for
byte. The Original starts with native Turbo generation and its KoO sampler,
Enhancer, RealESRGAN and SeedVR2 switches off. Its Power LoRA options are
empty, with PNG master and JPEG quality 93 outputs. Open your own working
copy to turn on an optional path or select a LoRA.

The six default downloads cover the official Turbo INT8 ConvRot checkpoint,
Qwen3VL FP8 encoder, Wan 2.1 FP32 VAE and both upscale paths. The Base SeedVR2
branch uses the saved **3B FP16** model. This image installs both upscalers so
either branch can be enabled after verification. The extra KoO Nodes Pack is
installed at a pinned revision. The KoO-named sampler route itself uses the
three RES4LYF classes.

## Build and deploy

1. Extract into a private GitHub repository with the hidden files intact.
   Push to `main` for validation.
2. Run **iPhoneKoO image validation** with **publish_candidate** enabled when
   ready to publish a private GHCR image. Use the immutable digest from the
   successful job summary. The Linux browser gate checks the main and fallback
   graph imports and reopening, with disposable model filename fixtures.
3. Deploy with [RUNPOD_SETTINGS.md](RUNPOD_SETTINGS.md). Click the ComfyUI link on
   port 8188 and open JupyterLab on port 8888. Set RunPod registry read
   credentials for the private image. Both apps have separate passwords.
4. In Container logs wait for each expected model to verify and the readiness
   marker. The System logs show host image pull and extraction. Downloaded
   assets live on the container disk.

Set `CIVITAI_TOKEN` to enable all ten listed style LoRAs, and use **Add Lora**
on node 5 to select them. The token needs access to the restricted RawGirl
file if you enable this set. For a private character, set `CHARACTER_LORA_URL`
to its Hugging Face /resolve/ file URL and bind an authorized `HF_TOKEN`.
That file appears in `models/loras/character/` after verification.
The assignment is optional and can run alongside the other weights.

Model jobs launch with both interfaces. Files over 400 MB transfer in two to
four concurrent ranges based on size. A sustained transfer rate below 2 MB/s
over 25 seconds opens a new connection at the next unwritten byte. File
progress includes the five-second interval speed. During finalization the
installer checks size, checksum and Safetensors integrity before publishing.
An installer error leaves both interfaces running for diagnosis.

The runtime splits its heavy Python environment into four stable layers.
CI checks reconstructed bytes and permissions and reports compressed sizes
after gzip publication. RunPod controls host pull and extraction scheduling.
See [MODEL_INVENTORY.md](MODEL_INVENTORY.md) for exact files and node revisions.
