"""Three-way still-image bake-off: Krea 2 Turbo vs Z-Image Turbo vs Qwen-Image 2.1.

Submits API-format graphs to a local ComfyUI (tested on ComfyUI 0.37.0).

These are the setups the published results were actually rendered with. They
are the author's PRODUCTION setups for Krea 2 and Z-Image, NOT the official
ComfyUI templates - see the README's "Setups" section.

  qwen    matches ComfyUI's official image_qwen_image_2_1_t2i.json. Core nodes.
  zimage  core nodes, but euler with no shift node. The official template uses
          res_multistep + ModelSamplingAuraFlow(shift=3).
  krea2   NEEDS two community node packs and a community VAE:
            - TextEncodeKrea2     (comfyui-krea2-text-encoder)
            - Krea2ModelSampling  (krea2-twostage-sampler)
            - krea2RealVae_v10.safetensors
          and, in the published run, a small community patch LoRA that alters
          Krea 2's content-refusal behaviour (not a style or quality LoRA).
          It is NOT named or distributed here. Set KREA2_PATCH_LORA below to
          reproduce exactly; leave it as None to run without it (recommended).

Nine prompts x four seeds x three models = 108 images.

Usage:
    python bakeoff.py                 # all three models
    python bakeoff.py qwen            # one model
Output lands in ComfyUI's output folder under bakeoff/.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request

SERVER = "http://127.0.0.1:8188"
SEEDS = [1001, 2002, 3003, 4004]

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(REPO, "prompts.json"), encoding="utf-8") as f:
    PROMPTS = json.load(f)


KREA2_PATCH_LORA = None   # see docstring; the published run used a refusal patch at 1.0


def krea2(prompt, seed, w, h, prefix):
    model = ["1", 0]
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "krea2_turbo_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_fp8_scaled.safetensors", "type": "krea2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "krea2RealVae_v10.safetensors"}},
    }
    if KREA2_PATCH_LORA:
        g["30"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"lora_name": KREA2_PATCH_LORA, "strength_model": 1.0, "model": model}}
        model = ["30", 0]
    g.update({
        # resolution-dependent shift; ComfyUI's built-in default is wrong for Krea 2 at 1024x1024
        "31": {"class_type": "Krea2ModelSampling", "inputs": {"model": model, "sampling_mode": "raw_dynamic",
               "width": w, "height": h, "manual_shift": 1.15}},
        "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "12": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["2", 0]}},
        "20": {"class_type": "TextEncodeKrea2", "inputs": {"prompt": prompt, "clip": ["2", 0]}},
        "21": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "er_sde",
               "scheduler": "simple", "denoise": 1.0, "model": ["31", 0], "positive": ["20", 0],
               "negative": ["12", 0], "latent_image": ["7", 0]}},
        "22": {"class_type": "VAEDecode", "inputs": {"samples": ["21", 0], "vae": ["3", 0]}},
        "58": {"class_type": "SaveImage", "inputs": {"images": ["22", 0], "filename_prefix": prefix}},
    })
    return g


def zimage(prompt, seed, w, h, prefix):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "11": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "12": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["2", 0]}},
        "21": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "euler",
               "scheduler": "simple", "denoise": 1.0, "model": ["1", 0], "positive": ["11", 0],
               "negative": ["12", 0], "latent_image": ["7", 0]}},
        "22": {"class_type": "VAEDecode", "inputs": {"samples": ["21", 0], "vae": ["3", 0]}},
        "58": {"class_type": "SaveImage", "inputs": {"images": ["22", 0], "filename_prefix": prefix}},
    }


def qwen(prompt, seed, w, h, prefix):
    return {
        "451": {"class_type": "UNETLoader", "inputs": {"unet_name": "qwen_image_2.1_int8_convrot.safetensors", "weight_dtype": "default"}},
        "453": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_8b_int8_convrot.safetensors", "type": "qwen_image", "device": "default"}},
        "454": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_2.1_vae_bf16.safetensors"}},
        "452": {"class_type": "TextEncodeQwenImage21", "inputs": {"clip": ["453", 0], "prompt": prompt, "negative_prompt": "", "resolution": 1024}},
        "456": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "458": {"class_type": "KSampler", "inputs": {"model": ["451", 0], "seed": seed, "steps": 25, "cfg": 1.0,
                "sampler_name": "euler", "scheduler": "simple", "positive": ["452", 0], "negative": ["452", 1],
                "latent_image": ["456", 0], "denoise": 1.0}},
        "457": {"class_type": "VAEDecode", "inputs": {"samples": ["458", 0], "vae": ["454", 0]}},
        "460": {"class_type": "SaveImage", "inputs": {"images": ["457", 0], "filename_prefix": prefix}},
    }


MODELS = {"krea2": krea2, "zimage": zimage, "qwen": qwen}


def post(path, body):
    req = urllib.request.Request(SERVER + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=60).read()


def run(model, key, seed):
    p = PROMPTS[key]
    g = MODELS[model](p["prompt"], seed, p["width"], p["height"], f"bakeoff/{key}_{model}_s{seed}")
    try:
        pid = json.loads(post("/prompt", {"prompt": g}))["prompt_id"]
    except urllib.error.HTTPError as e:
        print(f"{model} {key} s{seed} REJECTED:", e.read().decode()[:800])
        return
    t0 = time.time()
    while True:
        hist = json.loads(urllib.request.urlopen(f"{SERVER}/history/{pid}", timeout=30).read())
        if pid in hist:
            print(f"{model} {key} s{seed}: {hist[pid]['status'].get('status_str')} {time.time() - t0:.0f}s")
            return
        time.sleep(2)


if __name__ == "__main__":
    for model in (sys.argv[1:] or list(MODELS)):
        post("/free", {"unload_models": True, "free_memory": True})
        for key in PROMPTS:
            for s in SEEDS:
                run(model, key, s)
