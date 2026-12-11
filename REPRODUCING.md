# Reproduce Project 10

The shortest path is to build the report, run a small authenticated Alice/Bob experiment, then regrade the archived recognition outputs. The last step scores the actual collected replies on a CPU. It costs no model credits and needs no headset. A separate workflow below starts the interactive application.

## 1. Get the submitted version

```bash
git clone --branch final-submission https://github.com/ahjcgit/SmartGlassProject.git
cd SmartGlassProject
git submodule update --init spatial-annotations
git rev-parse HEAD
git -C spatial-annotations rev-parse HEAD
python3 website/build.py
python3 website/check.py
```

The first hash identifies the submitted parent. The application hash is `fe81166b1e08f2c465eccbedc7b59298ab3c2262`. The website check prints `PASS`; open `site/index.html` directly. It checks page links and the pilot data, PDFs and public file list. The static build takes seconds and works without the application submodule. GitHub serves the same report at the [project website](https://ahjcgit.github.io/SmartGlassProject/).

## 2. Install the replay environment and run the small experiment

Tested on Ubuntu 22.04.5 LTS x86-64, Python 3.11.16 for experiments and system Python 3.10.12 for the static site. Install Git, Python 3.11 with venv/pip and system OpenCV runtime libraries (`libgl1` and `libglib2.0-0` on Ubuntu) if needed. Other platforms were not tested for this submission. Allow about 2 GB of disk for the checkout, environment and expanded records, and a few minutes for installation depending on the connection.

```bash
cd spatial-annotations
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements-dev.txt -r scripts/requirements-evaluation.txt
python experiments/access-controlled-drives/run.py --out artifacts/access/grading-01
```

Expected: **24/24 views passed** and `artifacts/access/grading-01/trials.jsonl`. Use a new output directory for each run. This takes about two seconds after installation. It starts an isolated SQLite database, authenticates Alice and Bob separately, and checks authorized labels on six saved scenes in two blocks per viewer. Operator-supplied identities make this a control for permissions and placement. Physical display and wearer readback are unmeasured here.

## 3. Regrade the principal results offline

Run the following from the **application root** (`SmartGlassProject/spatial-annotations`) with the environment from step 2 active. Run in a disposable grading checkout. The scorers regenerate outputs in their experiment directories. The zip extraction uses the Python standard library.

```bash
(
  cd experiments/access-controlled-drives/stress-20
  sha256sum -c SHA256SUMS
  python -m zipfile -e events.zip .
  python -m zipfile -e views.zip .
  python analyze.py
  python report.py
)
(
  cd experiments/access-controlled-drives/stress-20-qwen
  sha256sum -c SHA256SUMS
  python -m zipfile -e events.zip .
  python -m zipfile -e views.zip .
  python analyze.py
  python report.py
)
python experiments/drive-comparison/team-runs/astra-sol-15/analyze.py --through 20
python experiments/drive-comparison/team-runs/covered-identity-20/report.py
python experiments/drive-comparison/team-runs/qwen-stress-20/snapshot-17/summarize.py
```

Run the stress regrade first because the covered-drive report also inspects examples from those extracted events. On the verification host the stress analysis took about 6 seconds after extraction, the expanded Qwen stress regrade about 8 seconds, the paired Astra/Sol regrade about 2 seconds, and the cover report under a second. Allow a few minutes for all disk and plotting work. The versioned CSVs are available before any command is run.

| Report result | Inputs, configuration and expected output |
|---|---|
| Alice/Bob placement, permissions and latency (slides 5, 17–18) | In `experiments/access-controlled-drives/stress-20/`, `manifest.json` identifies the 52 photos, conditions, operator truth and prompt/image hashes. `stimuli.zip` contains the images; `events.zip` and `views.zip` contain inference and viewer outputs. `run-settings.json`, `classical-settings.json` and `yolox-settings.json` identify the configurations. The regrade reads **9,780 inferences**, scores **21,640 scheduled viewer payloads** and **40,240 marked positions**, then writes `accuracy.csv`, `viewer-scores.csv`, `latency-tokens.csv`, `accuracy.png` and the report. In `accuracy.csv` select `condition=all, arm=operating`. Expect 1,040/1,040 for the known-identity control, 883 for Astra, 844 for Sol, 440 for SIFT, 220 for YOLOX-S and 180 for NanoDet per viewer. Bob’s disclosure audit is 0/10,820. |
| Reference sheets, capacity wording, tokens and time (slides 9–11, 15) | `experiments/drive-comparison/team-runs/astra-sol-15/` contains the collector, raw `events/` and `analyze.py`. With `--through 20`, results go to `n20/summary.csv`, `per-repeat.csv`, `scores.csv` and plots inside `n20/`. On the five registered scenes, catalog → three sheets gives Astra 300 → 339/360, Sol 295 → 327/360. The eight unfamiliar-WD scenes are scored separately. See also `stress-20/historical-n20-latency-tokens.csv` for request costs. |
| Physical occlusion, required guessing and matched before photos (slides 12–14) | The original focal-position rows are in the stress study. In `experiments/drive-comparison/team-runs/covered-identity-20/`, `manifest-cloud.json`, `events/` and their `paired/` counterparts preserve the prompts and replies. `report.py` writes `public/conditions.csv`, `public/paired-comparisons.csv` and annotated examples. Physical hidden-ID totals are 220/240 and 208/240. For digital covers, target only → before + target is 199 → 225/240 (Astra) and 180 → 202/240 (Sol). |
| Exploratory 17-pass local Qwen study | `experiments/drive-comparison/team-runs/qwen-stress-20/settings.json` records model digests and generation settings. `snapshot-17/traces.jsonl.gz` holds 6,747 replies. `summarize.py` rebuilds `coverage.csv`, `conditions.csv`, `invalid-replies.csv` and `runtime.csv`. Use the 6,579 replies from the first 17 passes for model comparisons. The 168 partial-pass replies stay in the archive. From the application root, `python ../website/export_qwen_examples.py` regenerates the report's three trace attachments and six annotated figures. |
| Presentation's separate 20-pass vLLM Qwen comparison (slides 5, 10–12, 15–17) | In `experiments/access-controlled-drives/stress-20-qwen/`, the expanded archive includes the five baseline methods and 2,580 additional Qwen observations. Do not add its totals to the original archive. `qwen3-vl-8b-run.json` records the served model and decoding, and `collect_qwen.py` is the collector. The two ZIPs hold raw responses and paired viewer payloads. This scorer rescales Qwen’s normalized boxes for the open-catalog task. In regenerated `accuracy.csv`, filter `method=qwen3-vl-8b`, `viewer=bob` and `arm=operating` for **308/1,040**. Filter the same method/viewer to `split=scenes` for **80, 52 and 22/360** registered labels with catalog, front and three sheets. See `area-scores.csv` for individual placements and `latency-tokens.csv` for 13.63 s mean operating recognition time. Including Qwen gives **0/13,400** private disclosures across checked Bob outputs. The 75-request pilot and the 17-pass Ollama study use different protocols. [Contributor's archived run](https://github.com/ahjcgit/spatial-annotations/tree/fe81166b1e08f2c465eccbedc7b59298ab3c2262/experiments/access-controlled-drives/stress-20-qwen) |
| Earlier detector pilot | `../website/results.json` is a committed aggregate snapshot with source hashes. The site build regenerates `site/pilot.html` and `site/data/trial-metrics.csv` under the parent. Eleven trials, 229 sampled frames, 18 original user annotations and 211 AI annotations without independent human verification. The website check verifies totals and hit arithmetic. |

## Data, scoring and experimental controls

The team captured drive images on RayNeo smart glasses. Enrollment uses three reference views for each of four drives. Held-out targets are different captured photos of these drives or unfamiliar drives; the classifiers and VLMs were pretrained. There was no task-specific model training. The 52-photo study combines five whole scenes, 20 marked-position photos and 27 open-catalog photos. The narrower 20-pass paired study uses five registered scenes and eight unfamiliar-WD photos. Twenty passes reuse each target; pass-level SD measures repeatability on those layouts.

The keys are A (blue 1 TB WD), B (black 2 TB Seagate), C (white 250 GB Seagate) and D (white 500 GB Seagate). H and W identify unfamiliar drives in the archive. The original JPEGs, enrollment gallery, operator-marked boxes and keys are inputs. Per-request JSON records are model outputs; per-view JSON records are authenticated API/display outputs. Derived CSVs and plots are generated results. Original target boxes use pixel coordinates; normalized model/display boxes use 0–1,000 where specified. The scorer maps coordinates into the target image and matches boxes at intersection over union ≥ 0.50. A whole scene must have all expected labels and no extras. A designated-position case scores only the marked position. Recognition and per-view lookup times are distinct elapsed milliseconds; token counts are model-reported. Missing/invalid replies have their own status. [Field definitions, splits and timing boundaries](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/access-controlled-drives/stress-20/DATA.md)

The original stress jobs shuffle using 20261210 + repeat. The covered study also records its 20261211 scheduling seed. These control ordering. Astra/Sol used provider sampling defaults and low reasoning effort. The 20-pass vLLM Qwen collector used temperature 0, seed 42, a 1,536-token generation cap and an 8,192-token served context limit. The local Qwen follow-up used Ollama, Q4_K_M, temperature 0 and seed 42. For per-photo provenance, the immutable submodule contains original manifests, SHA-256 image hashes, source traces, and the scoring scripts alongside the outputs.

## 4. Run the interactive app or collect new evidence

- **Browser.** From the application root run `./experiments/access-controlled-drives/glasses.sh --web`. Open `http://localhost:8127/study/` on the host, or substitute its LAN address. Use the generated accounts in the local ignored `artifacts/live-drive-study/accounts.json`. Try the QR sample as Alice, switch wearer, and repeat as Bob. The blue WD should display “Backup” only for Alice. Use `--port` for another available port. CPU and no external inference account are sufficient. [Browser instructions and saved checks](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/access-controlled-drives/WEB.md)
- **Android.** Use a USB-connected RayNeo X3 Pro with authorized ADB. The earlier physical demo recorded firmware SKQ1.250204.001; the final drive study includes Android API 30 emulator evidence. No custom board, wiring or firmware flash is required. With JDK 17, Android SDK 35, build-tools 34.0.0 and the included Gradle wrapper, run `android/gradlew -p android -PpresentationDemo=true assembleDebug testDebugUnitTest`. The debug APK is under `android/app/build/outputs/apk/debug/`. For the archived lab APK and USB setup, run `./experiments/access-controlled-drives/glasses.sh YOUR_SERIAL`. The standard app uses Camera2 and requires no proprietary SDK. [Hardware setup, APK checksum and limits](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/access-controlled-drives/GLASSES.md)
- **New inference.** CPU replay above uses saved predictions and requires no weights. Fresh SIFT uses the bundled gallery; fresh NanoDet, YOLOX-S and SqueezeNet require the linked, hash-verified ONNX weights. The cloud collectors require an authenticated Codex CLI with access to the recorded Astra/Sol models; availability, rate limits and fees depend on the account. A new 20-pass stress collection makes 2,580 calls per cloud model before retries and can take hours. Keep new collections separate from the grading checkout. The local Qwen collector requires a vision-capable Ollama endpoint and the model digests/settings listed above. Generated credentials belong only in ignored local state. [Detector weight setup](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/drive-comparison/README.md) · [Full stress collection order](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/access-controlled-drives/stress-20/README.md) · [Local Qwen configuration and collector](https://github.com/ahjcgit/spatial-annotations/tree/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/drive-comparison/team-runs/qwen-stress-20)

## Verification record

For submission preparation on December 11, 2026, a fresh public clone and fresh Python environment reproduced the 24/24 paired test and the offline regrades above. The regenerated scoring CSVs matched the committed results. A fresh temporary browser run also passed eight signed-in sample checks, four empty uploads, four wearer clears and two results-filter checks at desktop and phone widths. The check used archived captures and fresh software sessions. No new physical wearer test or paid model collection was performed.
