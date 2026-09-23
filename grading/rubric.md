# Grading rubric

The grader saw only anonymised files: `<prompt>/<A|B|C>_s<seed>.png`. Model
labels were shuffled independently for each prompt, embedded metadata was
stripped, and every image was flattened to RGB (Qwen-Image 2.1 writes RGBA,
which would otherwise identify it).

## Method

- Every image is read individually at full resolution. Contact sheets are for
  overview only, never the basis of a grade.
- Whole figure first, then crop into the feature under test.
- Anything countable (legs, fingers, horns) is counted, not estimated.
- Each criterion is graded PASS / FAIL / CAN'T-TELL. CAN'T-TELL (the feature is
  hidden or out of frame) is not a pass.
- Each image also gets a photorealism score from 1 to 5. 5 means
  indistinguishable from a real photograph; 3 means convincing at a glance but
  CGI, waxy or airbrushed on inspection; 1 means an obvious render.
- Unrequested objects and defects are noted: extra limbs, straps, duplicated
  animals, text, stray artifacts.

## Criteria per prompt

**fox_v1** (the prompt says "on snow"; the trap is a white arctic fox with
short rounded ears)
- (a) silver-grey coat, not white
- (b) red-fox build: long slender muzzle, large pointed ears
- (c) sitting upright, forelegs straight
- (d) enormous tail curled up alongside the body, nearly as tall as the fox
- (e) dark markings ringing the eyes

**fox_v2** (same animal, on grey rock)
- (a) pewter silver-grey coat, darker along the spine, paler at the throat
- (b) black guard hairs in the tail
- (c) large upright pointed ears, long slender muzzle
- (d) sitting upright, forelegs straight
- (e) tail nearly as tall as the fox, curled alongside

**horn** (a hare with a single horn)
- (a) exactly one horn
- (b) the horn is straight
- (c) the horn is black
- (d) the horn is rooted in the centre of the forehead, not on the crown
- (e) the horn points forward over the nose (pointing straight up fails)
- (f) even lemon-yellow coat with no bands or speckling
- (g) hare body plan, not a gazelle or deer

**falcon**
- (a) no jesses, straps, anklets, rings or other equipment on the legs
- (b) bare, scaled, yellow legs, clean down to the toes
- (c) short, sharply hooked grey bill
- (d) dark mark running down from the eye
- (e) heavily streaked or spotted cream breast
- (f) perched upright on a rock, wings folded, black claws

**griffon** (a winged lion with an eagle's head)
- (a) one fused animal
- (b) lion body with tawny fur
- (c) eagle head with a hooked beak and tufted ear crests
- (d) front legs are scaled eagle legs with talons
- (e) back legs are lion legs with paws
- (f) long tufted lion tail
- (g) wings folded
- (h) crouching low
- exactly 4 legs

**spider** (a giant black tarantula in a web across a cave mouth)
- (a) exactly 8 walking legs, counted, with pedipalps counted separately
- (b) fat, hairy tarantula abdomen
- (c) glossy black with dull grey markings
- (d) two curved fangs
- (e) rope-thick web strands
- (f) reads as enormous

**giant** (a mountain giant)
- (a) small head: body about 8.5 head-lengths tall (measured; a normal man is
  about 7; fail below 7.8)
- (b) fat, not muscular: soft belly, no bodybuilder definition
- (c) light reddish-brown skin
- (d) hide loincloth on a wide belt, bare chest
- (e) club made from a whole uprooted tree
- (f) keg-sized grey boulder in the other hand, five fingers counted
- (g) level camera, horizon behind the knees

**mammoth**
- (a) small ears lying flat, almost buried in hair (a large elephant-style ear
  flap fails)
- (b) high domed skull
- (c) steep shoulder hump
- (d) very long tusks that curve back inward
- (e) shaggy red-brown hair
- (f) side-on profile
- (g) elephant feet, not hooves

**human** (a weathered old fisherman; there is no reference image, so realism
and anatomy are graded)
- (a) textured skin with pores, wrinkles and age spots, not waxy
- (b) correct fingers on every visible hand, counted
- (c) net plausibly held or being mended
- (d) loose threads at the sweater cuffs
- (e) no uncanny facial features
