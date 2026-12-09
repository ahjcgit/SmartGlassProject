# Smart Glass experiment checkpoint · December 8, 2026

The RayNeo study asks whether the glasses can put the right saved note on a particular hard drive after the drives move. Field collection is complete for four enrolled drives. A conversational reviewer correctly named 17 of 18 drive appearances on five captured scenes and withheld one identity when its label was covered. In the December 6 team comparison, the best local-model result placed the correct identity and note on 6 of those 18 appearances. Correctly attaching notes without operator review remains an open problem. [Field evidence](spatial-annotations/experiments/context-labels/viewpoint-study/2026-12-03-four-drives/README.md) · [Team comparison](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/team-runs/comparison.csv)

## December 6 team comparison

Four models each attempted the same 75 requests. Each saw 25 saved photos under three conditions, in the table order **names only / front reference sheet / front, angled and back sheets**. All conditions included the written drive catalog. Whole-scene credit required a box overlapping the reference by at least 0.50 intersection over union, the correct physical drive ID, and its database note. The separate row task scored one position per photo, with 16 occupied and four empty. Failed requests earned zero. [Scoring protocol](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/LABEL_EXPERIMENT.md)

| Model | Valid replies / 75 | Correct scene overlays / 18 | Correct row decisions / 20 | Median valid request |
|---|---:|---:|---:|---:|
| Qwen3-VL 8B | 75 | 4 / 2 / 0 | 6 / 3 / 5 | 16.7 s |
| Qwen3-VL 2B | 73 | 6 / 0 / 1 | 5 / 5 / 5 | 42.4 s |
| Gemma 3 4B | 73 | 1 / 0 / 0 | 4 / 4 / 4 | 42.2 s |
| Gemma 3 12B | 12 | 1 / 0 / 0 | 0 / 0 / 1 | 106.7 s |

Qwen 2B with names only located all 18 drive appearances but assigned the wrong identity or note to 12. Adding reference sheets improved neither Qwen model’s whole-scene score in this run. On the rows, Gemma 4B earned all four of its points in every condition by leaving the four empty positions clear. It placed zero correct notes on occupied positions. [Per-condition measurements](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/team-runs/comparison.csv)

The full runs produced **233 valid replies from 300 attempts**. Gemma 12B accounts for 63 of the 67 failures, with one timeout, one disconnect and 61 refused connections. Its scores describe a partial run. The 18 successful smoke-test requests are separate. Request medians cover valid replies across all conditions. Qwen 8B ran on an NVIDIA L4 with vLLM, and the other models ran on an Intel i7 CPU with Ollama. [Run records and hardware](https://github.com/ahjcgit/spatial-annotations/tree/0352f3f/experiments/drive-comparison/team-runs)

## How the study reached this point

| Date | Experiment and result |
|---|---|
| Nov 10–19 | The detector pilot collected 11 physical-camera trials and 229 sampled frames. The glasses pilot then completed six timed trials. Large-text bottle trials took a median 10.187 s from capture orchestration to display acknowledgement, including review and tools. Post-response delivery took 184.5 ms. [Detector pilot measurements](website/results.json) · [Glasses timing archive](spatial-annotations/experiments/codex-glasses/2026-11-19/README.md) |
| Nov 24–30 | Showing the surrounding bottle image raised correct identities from 6/9 to 9/9 target regions. In ten later bottle practice takes, visual review and nearest appearance each identified 8/8 visible targets. Only visual review withheld both unsupported notes. The bottle field archive records 0/40 takes for each pair. [Context experiment](spatial-annotations/experiments/context-labels/2026-11-24/README.md) · [Bottle practice and field status](spatial-annotations/experiments/context-labels/viewpoint-study/2026-11-30/README.md) |
| Dec 3 | The team enrolled four drives with three reference views each, collected five practice takes, sealed 20 held-out row takes and captured five random-placement scenes. The operator confirmed drive identities at the reported positions. The conversational reviewer supplied the box edges. The original Qwen 2B replay matched one of 27 proposed boxes and returned `unknown` there. [Capture archive](spatial-annotations/experiments/context-labels/viewpoint-study/2026-12-03-four-drives/README.md) · [Replay analysis](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/README.md) |
| Dec 5 | Astra 6.2 and Sol 6.2 each returned 75/75 valid replies under an earlier prompt that allowed withholding. With all views, Astra placed 14/18 correct scene notes and Sol placed 13/18. On occupied row positions they scored 8/16 and 7/16 respectively. Both left all four empty positions clear. [Paired replay scores](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/codex-replay-summary.csv) |

## What remains

1. **Recover the incomplete Gemma 12B run.** Repeat the frozen plan after restoring the endpoint and retain both runs so the comparison preserves the observed failure rate. [Plan and replay instructions](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/team-runs/README.md)
2. **Complete the original blinded reviewer comparison.** Later model replays scored the 20 row photos against operator truth. The original conversational reviewer has no archived predictions for those rows. An independent reviewer can also check the box edges on the five random scenes. One operator and one four-drive gallery limit how far these results generalize. [Field protocol](spatial-annotations/experiments/context-labels/viewpoint-study/FOUR_DRIVES.md) · [Replay scope](https://github.com/ahjcgit/spatial-annotations/blob/0352f3f/experiments/drive-comparison/README.md)
3. **Verify physical alignment and optical latency on the glasses.** The wearer saw overlays on captured stills. Server response times and device acknowledgements leave open when a label becomes visible and whether it stays aligned as the wearer moves. [Display and timing evidence](spatial-annotations/experiments/codex-glasses/2026-11-19/README.md)

**Verification.** The working branch pins the December 3 capture archive at `734cbae`. This checkpoint also includes the December 8 publication on project `main` at `9da5505`. I verified the capture archive checksums, reproduced its five-scene CSV, and recomputed the team table from the four saved per-request decision files. [Published project revision](https://github.com/ahjcgit/SmartGlassProject/commit/9da5505) · [Published experiment revision](https://github.com/ahjcgit/spatial-annotations/commit/0352f3f)
