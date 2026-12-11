# Smart Glass Project

Shared spatial annotations on RayNeo smart glasses — UCLA ECE M202A.

[Project website](https://ahjcgit.github.io/SmartGlassProject/) · [Website source and publishing guide](website/README.md) · [Final presentation PDF](website/Revised_final_presentation.pptx.pdf)

## Primary deliverable: access-controlled drive labels on RayNeo

When Alice and Bob view the same drive, Alice should see the name and private status. Bob should see the name alone. The paired experiment fixes drive identity and changes the authenticated viewer. It measures per-drive attribution, disclosure during handoff, Android frame delivery and wearer readback. The software pilot passed 24/24 views. Physical readback is pending. [Protocol, lab command and pilot evidence](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/access-controlled-drives) · [52-photo stress experiment, timing and raw analysis data](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/access-controlled-drives/stress-20)

[Run the Alice/Bob experiment in a browser](spatial-annotations/experiments/access-controlled-drives/WEB.md) · [Install the live Alice/Bob Android app, capture a drive and display the authorized result](spatial-annotations/experiments/access-controlled-drives/GLASSES.md)

## Extension: recognizing visually ambiguous drives

VLMs supply a candidate identity when visible evidence is weak or a new drive resembles a registered one. The backend remains responsible for permissions. [Twenty-repeat comparison and coverage of obscured labels](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/drive-comparison/team-runs/astra-sol-15/n20)

### Earlier experiments

The December 10 local VLM runs add 52 vision-model replies on paired catalog and reference-sheet conditions. [Analysis and supporting traces](https://github.com/ahjcgit/spatial-annotations/blob/main/experiments/drive-comparison/ANALYSIS.md) · [Local VLM per-case scores](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/drive-comparison/team-runs/local-vlm-2026-12-10)

The December 8 unregistered-drive study tests whether notes are incorrectly assigned to a white HGST drive or a blue 250 GB WD that resembles the enrolled 1 TB WD. The portable archive includes 27 RayNeo photos, 64 marked drive appearances, the operator answer keys, and all 108 Astra 6.2 and Sol 6.2 responses. The completed study also includes 108 local Gemma replies. [Dataset and replay instructions](spatial-annotations/experiments/context-labels/viewpoint-study/2026-12-08-unregistered-drives/README.md) · [Checkpoint before the extension](CHECKPOINT-2026-12-08.md)

The December 6 four-drive comparison combines three local Ollama runs with thainguyen16’s Qwen 8B trace. The four models attempted the same 75 requests each and produced 233 valid replies in total. Gemma 3 12B returned only 12 valid replies after its endpoint stopped responding. The archive includes raw requests and replies, failed attempts, three smoke runs, condition-level scores and an offline dashboard. [Team results and downloads](https://github.com/ahjcgit/spatial-annotations/tree/main/experiments/drive-comparison/team-runs)

The November 30 viewpoint study completed ten practice takes with two enrolled bottles. Visual review and nearest appearance each identified 8/8 visible targets. Fixed position identified 5/8. Visual review withheld both unsupported notes. Resume at held-out field take 1. [Results, original frames and resume instructions](spatial-annotations/experiments/context-labels/viewpoint-study/2026-11-30/README.md).

The November 19 Codex-to-glasses pilot now preserves **six completed timed trials,
three failed attempts, and four earlier qualitative snapshots**. It includes original
frames, approximate boxes, brief visual rationales, display screenshots, separate
host/device clocks, sampled process resources, and wearer feedback. See the
[portable dataset, report and server analysis instructions](spatial-annotations/experiments/codex-glasses/2026-11-19/README.md).
The large-text bottle trials took a median 10.187 seconds from capture orchestration
to display-commit acknowledgement, including Codex review/tools; post-response
delivery took a median 184.5 ms. Isolated inference and optical latency were not
measured. Text was reported readable, but physical object alignment remains open.

The November 10 Milestone 3 pilot contains **11 physical-camera trials and 229 sampled frames** of a sanitizer bottle, a toy motorcycle, and an empty scene. The archived pilot page presents condition-level detection results, a paired NanoDet / YOLOX-S recorded-image comparison, CPU processing times, annotation provenance, and limitations. The larger detector improved recognition in these scenes but took about five times longer per median CPU model call. Results are preliminary: one instance per class, one trial per condition, and 211 of 229 reference annotations await independent human verification.

## Spatial annotations application

[Browse the application and setup guide](https://github.com/ahjcgit/spatial-annotations/blob/main/README.md)

The native Android client, FastAPI/SQLite backend, and browser companion support persistent public, private, and group notes. The current live demonstration uses RayNeo color capture and computer-hosted category detection with explicit selection of the registered object. QR UUIDs remain available for unique instance identity. Category detection alone cannot distinguish identical objects. World tracking and persistent AR anchors are not implemented.

The application is the [`spatial-annotations/`](./spatial-annotations) Git submodule,
with its own setup, tests, and history. It pins the object-note viewpoint
experiment on `main`, which also retains the offline
H0–H4 comparison and the separate live RayNeo bottle demonstration.

## Clone and run

```bash
git clone --recurse-submodules https://github.com/ahjcgit/SmartGlassProject.git
cd SmartGlassProject/spatial-annotations
```

Follow the experiment's README to start the backend and build the Android app.
For an existing clone, run from the **SmartGlassProject root**:

```bash
git pull --ff-only
git submodule update --init --recursive
```

### H0–H4 comparison on a laptop

From `SmartGlassProject/spatial-annotations`, follow the
[H0–H4 setup and run guide](spatial-annotations/docs/IDENTITY_H0_H4.md).
Its software demonstration creates a Python environment, generates a synthetic
dataset, runs all five methods with mock providers, and starts the viewer on port
8026. Open **http://localhost:8026** on the laptop running that command. The viewer
also listens on `0.0.0.0` for LAN access; choose a free port and leave 5173 reserved.

Generated datasets, credentials, databases, APKs, and local run artifacts are not
normally stored in Git. The explicitly archived November 19 camera evidence is
versioned under `spatial-annotations/experiments/codex-glasses/2026-11-19/` for
portable analysis. Recreate the synthetic results with the guide's commands; those
checks require no glasses or paid inference. They do not establish real laptop
recognition or VLM accuracy. For physical glasses capture and the live bottle demo,
use the application README instead.

## Update the experiment

The submodule pins a specific commit so a checkout is reproducible. To advance it
to the latest `main` revision configured in `.gitmodules`,
run from the SmartGlassProject root:

```bash
git submodule update --init --remote spatial-annotations
git add spatial-annotations
git commit -m "Update spatial annotations experiment"
```

Commit and push code changes from inside the experiment repository first, then
commit and push the updated submodule pointer here.

Once the application changes are on its `main` branch, advance the parent pin with the commands above and push the parent commit to `main`.
