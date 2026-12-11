# Project 10 · Shared Spatial Annotations with Smart Glasses

**UCLA ECE M202A · Alex Chang, Thai Nguyen and Ryan Zdral**

[Final web report](https://ahjcgit.github.io/SmartGlassProject/) · [Reproduce the results](REPRODUCING.md) · [Team contributions](CONTRIBUTIONS.md) · [Grading version](https://github.com/ahjcgit/SmartGlassProject/tree/final-submission)

A shared piece of lab equipment can have a public name and a private maintenance note. Our RayNeo X3 Pro prototype identifies a registered object in a camera frame, asks a FastAPI/SQLite backend for the signed-in wearer's permitted fields, and draws them on the corresponding object. In the drive study, Alice sees the name and status. Bob sees the name alone.

## Findings and limits

- With known drive identities, both viewers received the expected labels in **1,040/1,040 checks each**. The original permission audit found **0/10,820** disclosures to Bob. The extended audit adds 2,580 Qwen replies and finds **0/13,400**. Recognition was scored once and reused for the two separately authenticated viewer checks.
- With identities inferred, Astra placed every expected label correctly in **883/1,040** trials per viewer, Sol in **844/1,040**, SIFT in **440/1,040**, and Qwen3-VL 8B in **308/1,040**. The software replay and seven emulator captures test different parts of the pipeline. Physical wearer readback and optical alignment on the final drive scenes remain unmeasured.
- Phase 2 asks how well the recognition step handles similar or obscured drives. On five registered-drive scenes, three reference sheets raised correct placements from **300 to 339/360** for Astra and **295 to 327/360** for Sol. The separate local Qwen follow-up found that one front sheet helped 8B and three sheets reduced accuracy for all three local models. Repeated passes reuse the same photos. [Recognition results](https://ahjcgit.github.io/SmartGlassProject/#recognition) · [Matched Qwen traces](https://ahjcgit.github.io/SmartGlassProject/qwen-reference-followup.html#matched-traces)
- A separate laptop-GPU repeat used the five registered-drive scenes and ran each model five times at temperature 0.7 (Ollama, 4-bit weights, Intel Arc B390). There, three sheets raised Qwen3-VL 8B Instruct from **5.0 ± 0.7 to 12.0 ± 0.7 of 18** correct placements. Ministral 3 8B and MiniCPM-V 8B rarely boxed the right drive. This repeat's photos, runtime and sampling differ from the 17-pass follow-up. [Five-round results and raw replies](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/drive-comparison/team-runs/local-vlm-gpu-n5-2026-12-11)

## Start here

```bash
git clone --branch final-submission https://github.com/ahjcgit/SmartGlassProject.git
cd SmartGlassProject
git submodule update --init spatial-annotations
python3 website/build.py
python3 website/check.py
```

Open `site/index.html` for the report. These two Python commands need only the standard library. For the **24-view Alice/Bob smoke test**, full offline regrades, interactive browser app, Android build and data definitions, follow [REPRODUCING.md](REPRODUCING.md). A public checkout contains the photos and saved evidence for the principal pipeline replay. The same checkout includes the original 20-pass Qwen vLLM replies and the independent 17-pass local Qwen snapshot.

| Location in the checkout | Purpose and entry points |
|---|---|
| `website/` | Final report and input assets. `index.html` is the primary report, `qwen-reference-followup.html` the exploratory study, and `pilot.html` the historical detector pilot. `build.py` publishes to `site/` and `check.py` checks the export. [Publishing guide](website/README.md) |
| `spatial-annotations/backend/`, `android/` | FastAPI/SQLite service and browser client, Kotlin Android camera and binocular display client. The optional `backend-improvements/` submodule is a separate development branch. The graded pipeline runs without it. |
| `spatial-annotations/experiments/access-controlled-drives/` | Primary experiment. `run.py` runs the known-identity smoke test, `glasses.sh --web` starts the interactive app, and `stress-20/` holds inputs, archives, configuration, scores and plots. |
| `spatial-annotations/experiments/context-labels/`, `experiments/drive-comparison/` | Operator truth, capture records, reference galleries and Phase 2 collectors, model replies and scorers. [Experiment inventory](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/SLIDE-EXPERIMENT-INVENTORY.md) |
| `spatial-annotations/scripts/`, `docs/`, `demo/`, `deploy/` | Model preparation and evaluation tools, hardware and app guides, example fixtures and optional service deployment. [Application setup](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/README.md) |
| `documents/` | Original editable PowerPoint decks for both presentations. |
| `.github/workflows/static.yml` | Builds and checks the static report before GitHub Pages deployment. |
| `CHECKPOINT-2026-12-08.md` | Historical checkpoint before the final studies. [Checkpoint](CHECKPOINT-2026-12-08.md) |

## Presentations and credits

- [Midterm checkpoint PDF · November 12, 2026](website/P10-M202A-Midterm-Checkpoint.pdf) · [Editable midterm slides](documents/P10-M202A-Midterm-Checkpoint.pptx)
- [Final presentation PDF · December 11, 2026 revision](website/Revised_final_presentation.pptx.pdf) · [Editable final slides](documents/Revised_final_presentation%20%281%29.pptx)

Both PDFs and both original PowerPoint decks are stored in Git and served directly by Pages. [Contributions and third-party credits](CONTRIBUTIONS.md)
