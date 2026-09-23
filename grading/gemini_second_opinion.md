# Second opinion: Gemini (NOT blind, NOT full resolution)

As a cross-check, the author also gave the nine labelled contact sheets from
`sheets/` to Google Gemini, with the same criteria. **This is a weaker grade
than the blind one, for two reasons:**

- **It was not blind.** The sheets show the rows in a fixed order (Krea 2,
  Z-Image, Qwen 2.1). Gemini called them A/B/C, but the order was the same on
  every sheet.
- **It was not at full resolution.** Each tile is about 340 px wide, and fine
  features like leg counts, fingers and fangs can't be resolved reliably at
  that size.

Gemini's winners, with its A/B/C row labels decoded:

| prompt | Gemini | blind grader | agree? |
|---|---|---|---|
| fox_v1 | Qwen | Krea 2 | **no** |
| fox_v2 | Qwen | Qwen | yes |
| horn | Qwen | Qwen | yes |
| falcon | Krea 2 | Krea 2 | yes |
| griffon | Qwen | Qwen | yes |
| spider | tie (no winner) | Qwen | **no** |
| giant | Qwen | Qwen | yes |
| mammoth | Qwen | Qwen | yes |
| human | Qwen | Qwen | yes |

**Winners agree on 7 of 9.** The two graders disagree often on individual
criteria, as expected given the resolution gap.

On the spider, Gemini called Qwen's four images "low-realism, bizarrely
segmented alien bugs". The author checked this at full resolution and it does
not hold up: Qwen seed 3003 is a clean photographic tarantula with visible
fangs. That is the main reason this grade is recorded as a second opinion and
not as a result.

Gemini's full report is not included. Its per-image calls were made from
thumbnails and have not been verified one by one.
