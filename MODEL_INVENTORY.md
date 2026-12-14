# Model and node inventory

Model paths are relative to `/opt/ComfyUI/models/`. The lock manifest has byte counts and SHA-256 digests.

| File and destination | Loader | Size (MB) | Source |
|---|---|---:|---|
| `diffusion_models/krea2_turbo_int8_convrot.safetensors` | 1 | 13,492.69 | [Pinned download](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/diffusion_models/krea2_turbo_int8_convrot.safetensors) · Nonzero byte-range probe passed. |
| `text_encoders/qwen3vl_4b_fp8_scaled.safetensors` | 2 | 5,242.47 | [Pinned download](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/text_encoders/qwen3vl_4b_fp8_scaled.safetensors) · Nonzero byte-range probe passed. |
| `vae/Wan2_1_VAE_fp32.safetensors` | 3 | 507.59 | [Pinned download](https://huggingface.co/Kijai/WanVideo_comfy/resolve/8260d429d19fd7a72304cad059160b95d843913f/Wan2_1_VAE_fp32.safetensors) · Nonzero byte-range probe passed. |
| `upscale_models/RealESRGAN_x2plus.pth` | 24 | 67.06 | [Pinned download](https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth) · Nonzero byte-range probe passed. |
| `SEEDVR2/seedvr2_ema_3b_fp16.safetensors` | 30 | 6,783.02 | [Pinned download](https://huggingface.co/numz/SeedVR2_comfyUI/resolve/09ced71023636e9bc8cdf9cdecfb2625d1e691e8/seedvr2_ema_3b_fp16.safetensors) · Nonzero byte-range probe passed. |
| `SEEDVR2/ema_vae_fp16.safetensors` | 31 | 501.32 | [Pinned download](https://huggingface.co/numz/SeedVR2_comfyUI/resolve/09ced71023636e9bc8cdf9cdecfb2625d1e691e8/ema_vae_fp16.safetensors) · Nonzero byte-range probe passed. |
| `loras/lenovo_krea2.safetensors` | 5 Power LoRA (manual selection) | 114.32 | [Pinned download](https://civitai.red/api/download/models/3075606?fileId=2954661) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/SEEDRAAI-UNPOSED-KREA2TURBO-v1.0.safetensors` | 5 Power LoRA (manual selection) | 234.68 | [Pinned download](https://civitai.red/api/download/models/3481276?fileId=3387976) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/SeedraAI REAL - Natural Photography V2.safetensors` | 5 Power LoRA (manual selection) | 234.68 | [Pinned download](https://civitai.red/api/download/models/3470538?fileId=3374662) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/RawGirlSpicyV4[Restricted].safetensors` | 5 Power LoRA (manual selection) | 228.59 | [Pinned download](https://civitai.red/api/download/models/3428356?fileId=3323804) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/RealisticSnapshotKrea2V2.safetensors` | 5 Power LoRA (manual selection) | 1,562.41 | [Pinned download](https://civitai.red/api/download/models/3371723?fileId=3260432) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/Realistic-Face-Krea-2-V1.safetensors` | 5 Power LoRA (manual selection) | 1,562.41 | [Pinned download](https://civitai.red/api/download/models/3402256?fileId=3293002) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/krea-smartphone-photo-slider.safetensors` | 5 Power LoRA (manual selection) | 28.63 | [Pinned download](https://civitai.red/api/download/models/3151907?fileId=3032561) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/RealismSlider-v1.safetensors` | 5 Power LoRA (manual selection) | 6.72 | [Pinned download](https://civitai.red/api/download/models/3132956?fileId=3013604) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/skindetails_krea2_loraholic.safetensors` | 5 Power LoRA (manual selection) | 7.20 | [Pinned download](https://civitai.red/api/download/models/3097834?fileId=2977474) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |
| `loras/Detailer-KREA2.safetensors` | 5 Power LoRA (manual selection) | 11.52 | [Pinned download](https://civitai.red/api/download/models/3068874?fileId=2947586) · Civitai file ID and SHA-256 verified from release metadata. Authenticated transfer pending. |

| Node pack | Revision | Exact graph classes |
|---|---|---|
| [rgthree-comfy](https://github.com/rgthree/rgthree-comfy) | `1.0.2605082257` | `Power Lora Loader (rgthree)` |
| [krea2-enhancer](https://github.com/perfectgf/ComfyUI-Krea2-Enhancer) | `bcf96696fd8c662df5548d796a300f28d5511fc2` | `Krea2T-Enhancer-Advanced` |
| [comfyui-kjnodes](https://github.com/kijai/ComfyUI-KJNodes) | `2a64f592a9b27166642527dd42f759bc73431286` | `SaveImageKJ`, `VRAM_Debug` |
| [res4lyf](https://github.com/ClownsharkBatwing/RES4LYF) | `0dc91c00c4c3fb38e7874fcd7a2a327765e8882c` | `ClownOptions_DetailBoost_Beta`, `ClownsharKSampler_Beta`, `ClownsharkChainsampler_Beta` |
| [seedvr2_videoupscaler](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) | `2.5.10` | `SeedVR2LoadDiTModel`, `SeedVR2LoadVAEModel`, `SeedVR2VideoUpscaler` |
| [koo-nodes-pack](https://github.com/kooailab/koo-nodes-pack) | `5655367671b95b1d7da58d6cce092b8c8d288282` | Additional pack included by request |

The pinned KJNodes revision includes the five saved export widgets, including JPEG format and quality. The older 1.1.9 source lacked those last two controls. The saved KoO sampler nodes come from RES4LYF at the exact donor commit. Both graph files open in the same runtime.
