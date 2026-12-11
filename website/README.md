# Experiment website

The course project homepage presents the revised final presentation, account-specific drive labels, and the recognition experiments. The four overlay and before/after images in `website/figures/` come from the uploaded PDF. The build publishes that same PDF as `presentation.pdf`, the midterm PDF as `midterm.pdf`, and both original PowerPoint files from `documents/` as downloadable PPTX files. The November detector pilot is archived at `pilot.html` with its original interactive results table and downloads. The homepage leads with the detection-to-authorized-label pipeline and its six-method comparison. Phase 2 contains the recognition experiments from the final slides. The separate qwen-reference-followup.html page uses the 17 matched local passes for exploratory analysis. The matched examples on that page contain model responses and scored boxes from pass 1. To regenerate their JSON attachments and annotated figures with the pinned experiment submodule, run `website/export_qwen_examples.py` with Python and Pillow. Both pages work without JavaScript.

## Preview and validate

Check port availability first, then:

```bash
python3 website/build.py
python3 website/check.py
python3 -m http.server 8020 --bind 0.0.0.0 --directory site
```

Open `http://localhost:8020`, or `http://<computer-LAN-IP>:8020` from another device.

## Update measurements

From the parent repository, with the completed pilot available locally:

```bash
python3 website/build.py --pilot spatial-annotations/artifacts/evaluation/pilot
python3 website/check.py
```

The builder copies an explicit allowlist of aggregate fields into `website/results.json`. It never publishes raw JPEGs, notes, credentials, or capture endpoint addresses. The snapshot records the source archive and analysis hashes. Review the HTML narrative and headline values when importing a new experiment: these values belong to the November 10 pilot archive. Update the final narrative in `website/index.html` from the revised presentation and linked study records.

All detector accuracy and placement values currently use 18 original user annotations and 211 AI visual annotations without independent human verification. Preserve that qualification. Report one trial per condition and avoid interpreting sampled frames as independent repetitions. Timing is from the recorded CPU replay, not sensor-to-display latency.

## Publish

GitHub Actions builds and checks pull requests. Changes under `website/` or to the workflow on `main` deploy the generated `site/` directory. For a later change confined to `documents/`, dispatch the existing Pages workflow to refresh the public slide downloads. The application submodule is not required to build the website; its checked-in evidence snapshot is sufficient.

One-time repository setup: **Settings → Pages → Build and deployment → Source: GitHub Actions**. This requires an owner, maintainer, or account with permission to manage Pages settings. If Pages is disabled, the build can pass while the deployment fails until that setting is enabled. After enabling, rerun the failed deployment or dispatch **Build and deploy experiment website** from Actions.

Expected URL: https://ahjcgit.github.io/SmartGlassProject/

The parent grading tag is `final-submission`. The homepage footer links its build commit. The submitted application pin includes the original permission audit, the expanded 20-pass Qwen evidence and the independent 17-pass snapshot. Historical report links keep their original evidence revisions.
