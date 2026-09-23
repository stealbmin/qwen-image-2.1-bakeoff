# Blind grader report

The grader was an AI agent (Claude, run as an adversarial QA agent). It was
given only the anonymised files and `rubric.md`, and was told not to open the
key, the render folder or the scripts; it reported that it did not. It viewed
every image at full resolution and cropped features at 1-4x. Dark spider
images were brightened, with a grid overlaid for counting.

**Labels are decoded to model names below, using `key.json`, after grading.**
P = pass, F = fail, ? = can't tell (not a pass), photo = photorealism 1-5.
Text in quotation marks is the grader's own wording.

## Winners

| prompt | winner | ranking | grader confidence |
|---|---|---|---|
| fox_v1 | Krea 2 | Krea 2 > Qwen > Z-Image | medium |
| fox_v2 | Qwen, narrowly | Qwen > Krea 2 > Z-Image | medium |
| horn | Qwen | Qwen > Krea 2 ≈ Z-Image | high |
| falcon | Krea 2 | Krea 2 > Qwen > Z-Image | medium-high |
| griffon | Qwen | Qwen > Krea 2 > Z-Image | high |
| spider | Qwen | Qwen >> Krea 2 > Z-Image | high |
| giant | Qwen | Qwen > Z-Image > Krea 2 | **low** |
| mammoth | Qwen | Qwen > Krea 2 > Z-Image | high |
| human | Qwen | Qwen > Z-Image > Krea 2 | high |

Grader's overall verdict: none of the 108 images was usable as a final image without fixes.

## fox_v1

Criteria: (a) silver-grey coat, (b) red-fox build, (c) sitting upright,
(d) tall tail alongside, (e) eye markings.

- **Krea 2:** 19/20 passes; photo 4 on all seeds.
  - Seed 1001 fails (d): the tail lies flat on the snow.
  - Seeds 2002 and 4004 have nearly the same face and pose.
- **Qwen:** 17/20 passes with 2 can't-tells; photo 5 on all seeds.
  - Eye markings are faint on two seeds.
  - Seed 4004 fails (d): the tail curls around the feet.
- **Z-Image:** 12/20 passes with 4 can't-tells; photo 3.
  - It renders a gray-fox (*Urocyon*) head with a banded tail and tan flanks.
  - The fur is "airbrushed at 3x".
  - Seeds 2002 and 4004 repeat the same animal and pose as 1001.
- No model produced an arctic fox.

## fox_v2

Criteria: (a) pewter coat with darker spine and paler throat, (b) black guard
hairs in the tail, (c) ears and muzzle, (d) sitting upright, (e) tall tail
alongside.

- **Qwen:**
  - The only model with a clearly paler throat and darker spine.
  - Tall tail on 3 of 4 seeds.
  - Defects: a malformed paw on seed 2002, a milky eye on seed 3003, and a crosshatch texture on the rock on seed 4004.
- **Krea 2:**
  - Coat (a) graded can't-tell: it renders a black-chested silver fox.
  - Tall tail on 3 of 4 seeds.
  - Cleaner anatomy than Qwen.
- **Z-Image:**
  - A gray fox with rust flanks.
  - Tall tail on 0 of 4 seeds.
  - The four seeds are nearly identical.

## horn

Criteria: (a) exactly one horn, (b) straight, (c) black, (d) rooted on the
forehead, (e) points forward, (f) even lemon coat, (g) hare body plan.

| | even lemon coat | points forward | notes |
|---|---|---|---|
| **Qwen** | 4/4 | 1/4 | Seed 1001 has two horns. Seed 2002's horn looks laid on rather than grown. Coats look dyed or like taxidermy. Photo 3. |
| **Krea 2** | 0/4 | 0/4 | Ridged, curved, gazelle-type horns, mostly on the crown. Speckled coat. Photo 4. |
| **Z-Image** | 0/4 | 0/4 | Seed 1001 has no horn. The others have a needle-thin spike straight up from the crown. Photo 4. |

## falcon

Criteria: (a) no jesses, (b) bare yellow legs, (c) grey hooked bill, (d) dark
mark down from the eye, (e) streaked breast, (f) upright on a rock with black
claws.

- **Krea 2:** passes every criterion on all 4 seeds, with the strongest markings; photo 4.
- **Qwen:** passes every criterion on all 4 seeds, but seeds 2002-4004 have a crosshatch texture on the rock and toes.
- **Z-Image:** "Reads as a hawk (buteo), not a falcon": pale yellow iris, large cere, and the eye stripe runs back rather than down.
- All 12 images have bare yellow scaled legs, black claws and no equipment.

## griffon

All 12 images have exactly 4 legs.

| | scaled eagle front legs | notes |
|---|---|---|
| **Qwen** | **4/4** | "Sculpted, woven-looking feathers." Photo 3. Wings half-raised on 2 seeds. **Two tails** on seed 4004. |
| **Krea 2** | 1/4 | Feathered forelegs that end in lion paws on 3 seeds. Photo 3-4. |
| **Z-Image** | 0/4 | "Wrong-animal substitution: a winged lion". A separate eagle is perched on its back on 2 seeds, and seed 4004 has no eagle head at all. Photo 4. |

## spider

Pedipalps were counted separately wherever they could be told apart.

| | exactly 8 legs | legs counted per seed | notes |
|---|---|---|---|
| **Qwen** | **2/4** | 8, 12, 8, 12 | Seed 3003 has two black curved fangs clearly visible: "the best image in the whole bakeoff for its prompt". Photo 5. |
| **Krea 2** | 0/4 | 10, 9, 10, 10 | No short palp pair is visible. Cream and orange bands. Photo 4. |
| **Z-Image** | 0/4 | 10-12, plus palps | Sits on a sand floor. Pink joint rings, plastic sheen. Photo 3. |

No model rendered rope-thick web strands.

## giant

Ratio = standing height divided by head height. A normal man is about 7; the
target is 8.5.

- **Qwen:**
  - Ratios 7.7, 9.5, 9.1 and 10.0.
  - Grader's caution: the last three are "inflated. The extreme low camera angle and a tilted-back head shrink the head, so the pass comes from the forbidden angle, not from proportion." They are scored can't-tell.
  - Fat, not muscular: pass. Warm skin.
  - A "woven micro-texture on the boulder" on 3 of 4 seeds.
- **Z-Image:**
  - Ratios 8.3, 7.5, 8.9 and 7.5.
  - Fails "fat, not muscular" on all 4: "bodybuilder arms and chest".
  - The club is a thin sapling. Seed 3003 shows 4 fingers.
- **Krea 2:**
  - Ratios 7.1-7.6: fails head size.
  - Pale, ruddy skin.
  - Best photograph (photo 5) and best tree club, but "reads as a large fat man, not a giant".
- A level camera appeared on 0 of 12 images.
- Grader: "If head size is judged only on level shots, all three fail and it is effectively a tie."

## mammoth

| | small buried ears | notes |
|---|---|---|
| **Qwen** | **4/4** | Passes 23 of 28 criteria. The hump is weak on 2 seeds, and the feet are hidden in fur on 2. Photo 5. |
| **Z-Image** | 2/4 | One ear is "curled like a ram's horn", with a pale bald patch on the forehead. Tusks do not curve inward. Photo 4. |
| **Krea 2** | 0/4 | "Asian-elephant ear flaps", bare wrinkled skin on the legs, a three-quarter view, and 4 near-identical seeds. Photo 4. |

## human

Every visible hand was checked. All three models had 5 digits wherever they
could be counted, correct joints, and no extra or fused fingers.

- **Qwen:** 20/20, photo 5. Frayed cuffs, full head in frame.
- **Z-Image:** photo 5. Cuffs intact rather than frayed, and the top of the head is cropped on all 4 seeds, cutting through the eyes on 2.
- **Krea 2:** photo 3. "Over-embossed, crackled skin texture" and smudge stains on the sweaters.

## Least certain, per the grader

1. **giant, the whole ranking.** It is the weakest result in the report.
2. **Krea 2's spider leg counts (9-10).** The images are dark and the legs overlap. A pair of palps drawn at leg length would bring three seeds to 8.
3. **horn angle** on Qwen seed 2002 and Krea 2 seeds 2002/3003, which fall between "up" and "forward".
4. **Borderline coat and throat calls** on both fox prompts.

The grader also recorded one self-correction: its first-pass notes on fox_v1
Krea 2 were wrong, and were fixed on a full re-view before the table was
written.
