# Qwen-Image 2.1 vs Krea 2 Turbo vs Z-Image Turbo: a blind still-image bake-off

This compares three local text-to-image models on 9 hard prompts with 4 seeds
each, 108 images in total. Every image was graded blind, at full resolution,
against a written per-prompt rubric. All 108 images are included, along with
the prompts, the grading key and the script that rendered them.

**Result: Qwen-Image 2.1 won 7 of 9 prompts, Krea 2 won 2 and Z-Image won
none.** Photorealism was close to a tie. Read [Setups](#setups) and
[Caveats](#caveats) before drawing conclusions: only the Qwen setup is the
official ComfyUI template.

## Results

| prompt | tests | winner | ranking | grader confidence |
|---|---|---|---|---|
| fox_v1 | silver-grey fox on snow (the trap is an arctic fox) | Krea 2 | Krea 2 > Qwen > Z-Image | medium |
| fox_v2 | same fox on rock, subtle coat gradient | Qwen | Qwen > Krea 2 > Z-Image | medium |
| horn | hare with one straight forward-pointing horn | Qwen | Qwen > Krea 2 ≈ Z-Image | high |
| falcon | wild falcon, no falconry equipment | **Krea 2** | Krea 2 > Qwen > Z-Image | medium-high |
| griffon | lion body, eagle head and eagle front legs | Qwen | Qwen > Krea 2 > Z-Image | high |
| spider | tarantula with exactly 8 legs | Qwen | Qwen >> Krea 2 > Z-Image | high |
| giant | fat giant with a small head | Qwen | Qwen > Z-Image > Krea 2 | **low** |
| mammoth | small buried ears, not elephant ears | Qwen | Qwen > Krea 2 > Z-Image | high |
| human | old fisherman: skin, hands and fingers | Qwen | Qwen > Z-Image > Krea 2 | high |

| | Krea 2 Turbo | Z-Image Turbo | Qwen-Image 2.1 |
|---|---|---|---|
| prompts won | 2 | 0 | 7 |
| mean photorealism (1-5) | 3.9 | 3.9 | 4.1 |
| steps | 8 | 8 | 25 |
| median seconds per image* | 10 | 8 | 14 |

\*Measured on an RTX 5070 Ti 16 GB at 1408x1216 with ComfyUI 0.37.0. These are
median single-render times, so treat them as rough.

### What stood out

- **Countable anatomy is where Qwen pulled ahead.**
  - Scaled eagle front legs on the griffon: Qwen 4/4, Krea 2 1/4, Z-Image 0/4. Z-Image drew a winged lion, sometimes with a separate eagle perched on it.
  - Exactly 8 spider legs: Qwen 2/4, Krea 2 0/4, Z-Image 0/4. No model is reliable here.
  - Small, buried mammoth ears: Qwen 4/4, Z-Image 2/4, Krea 2 0/4. Krea 2 draws elephant ear flaps.
- **Krea 2 is the best at bird markings.** It passed every falcon criterion on all 4 seeds, with the strongest markings. Z-Image drew a hawk.
- **Qwen's recurring defect is a fine crosshatch or woven texture on stone and other hard surfaces.** It appears on 3 of 4 falcon rocks, 3 of 4 giant boulders and 1 of 4 fox_v2 rocks. It is worth checking for on every Qwen image.
- **No model managed the scale cues.** A level camera on the giant: 0/12. Rope-thick web strands on the spider: 0/12.
- **Hands were fine on all three models.** On the human prompt every visible hand had 5 correct fingers. Differences came from skin texture and framing.

Browse the evidence:

- `sheets/`: one sheet per prompt. Rows are Krea 2, Z-Image and Qwen 2.1; columns are the 4 seeds.
- `images/<prompt>/`: every image. These are JPEG q90 copies of the originals, flattened to RGB.

## Method

- **Balanced prompts.** The 9 prompts were chosen so each model had cases it was already known to win:
  - fox_v1 and horn are prompts Krea 2 had previously failed.
  - fox_v2, falcon and griffon are prompts Krea 2 had previously passed.
  - The spider legs and human skin had previously gone to Krea 2 over Z-Image.
  - The giant's proportions and the mammoth's ears were previously Z-Image wins.
  - Eight prompts are used verbatim from an earlier creature-image project, where they were written and tuned for Krea 2. `human` is new.
  - The full text is in `prompts.json`.
- **Same inputs everywhere.** Every model got the same prompt, the same canvas (1408x1216 or 1216x1408) and the same seeds (1001, 2002, 3003, 4004).
- **Blind grading.** The grader got anonymised copies, `<prompt>/<A|B|C>_s<seed>.png`.
  - Labels were shuffled independently for each prompt; see `grading/key.json`.
  - Embedded metadata was stripped.
  - Every image was flattened to RGB, because Qwen-Image 2.1 writes RGBA files, which would have given it away.
- **The grader.** An AI agent (Claude), run as an adversarial QA grader.
  - It worked at full resolution, crop by crop, following `grading/rubric.md`.
  - It counted features that can be counted rather than estimating them.
  - It scored each criterion PASS, FAIL or CAN'T-TELL (hidden features are not passes), and gave each image a 1-5 photorealism score.
  - Its report, decoded after grading: `grading/blind_grader_report.md`.
- **A second opinion.** Gemini graded the labelled low-resolution sheets, so its grade was neither blind nor full resolution. It picked the same winner on 7 of 9 prompts. See `grading/gemini_second_opinion.md` for where it differs and why it is not counted as a result.

## Setups

**This is not an official-template vs official-template comparison.** Each
model ran on the setup the author actually uses:

| | setup used | official ComfyUI template |
|---|---|---|
| **Qwen-Image 2.1** | int8_convrot UNet, `qwen3vl_8b_int8_convrot` encoder, `qwen_image_2.1_vae_bf16`, euler/simple, 25 steps, cfg 1 | **same** |
| **Z-Image Turbo** | bf16 UNet, `qwen_3_4b` encoder, `ae` VAE, euler/simple, 8 steps, cfg 1, no shift node | res_multistep + `ModelSamplingAuraFlow` shift 3 |
| **Krea 2 Turbo** | int8_convrot UNet, `qwen3vl_4b_fp8_scaled` encoder, er_sde/simple, 8 steps, cfg 1, plus the community items listed below | `CLIPTextEncode`, `qwen_image_vae`, euler/simple, 8 steps |

The Krea 2 setup uses these community additions:

- `TextEncodeKrea2`, from the comfyui-krea2-text-encoder node pack.
- `Krea2ModelSampling`, from the krea2-twostage-sampler pack: a resolution-dependent shift, raw_dynamic with manual shift 1.15.
- A community VAE, `krea2RealVae_v10`.
- **A small community patch LoRA at strength 1.0 that alters Krea 2's content-refusal behaviour.**
  - It is not a style or quality LoRA.
  - It is not named or included here.
  - The script runs without it by default.
  - None of the 9 prompts involves the kind of content it exists to unblock.

The Krea 2 and Z-Image setups were tuned against the author's own work, so
they may be better or worse than the official templates on these prompts. That
was not measured. A re-run on the official templates was started and then
abandoned, so those results are not reported.

## Caveats

- **The sample is small:** 9 prompts × 4 seeds. Most prompts were decided by clear gaps, but fox_v1, fox_v2 and giant were close. The grader rated its giant ranking low confidence, and the giant is also where the steep camera angle undermined the head-size measurement.
- **A single blind grader**, and it is an AI model. Its report records one self-correction. The second grader was not blind.
- **Unequal compute.** Qwen ran 25 steps against 8 for the two distilled models, and took 1.4-1.75× as long per image.
- **The prompts were written for Krea 2.** That should bias the test towards Krea 2, not against it.
- **Only one prompt features a human, and it is not a portrait test.** Most prompts are creatures and hybrids.
- **Not tested:** LoRAs, image editing and reference images, text rendering, and styles other than photographic.

## Reproducing

1. Install ComfyUI (tested on 0.37.0) and the model files listed under [Setups](#setups).
2. For Krea 2, also install the two node packs and the VAE listed above.
3. Start ComfyUI on `127.0.0.1:8188`, then run:

```bash
python scripts/bakeoff.py
```

To render one model only, name it: `python scripts/bakeoff.py qwen` (the others
are `krea2` and `zimage`). Output goes to ComfyUI's output folder under
`bakeoff/`. Seeds should reproduce closely on the same hardware and version,
but may not be bit-identical elsewhere.

## Licences

- **Code** (`scripts/`): MIT. See `LICENSE`.
- **Images, sheets and text**: CC BY-NC 4.0. See `LICENSE-CONTENT`. The
  licence is non-commercial because one of the three models behind the images
  carries a non-commercial licence.
- **The models themselves are covered by their own licences, not by this
  repository's:**
  - Qwen-Image 2.1: Qwen research licence, non-commercial.
  - Z-Image Turbo: Apache 2.0.
  - Krea 2: Krea 2 Community License.
