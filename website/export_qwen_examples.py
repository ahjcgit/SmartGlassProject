"""Refresh the public trace excerpts and plotted boxes from the pinned experiment checkout.

Run with Pillow in the experiment Python environment. The Pages build uses the
committed outputs and does not require the submodule, Pillow or the raw photos.
"""
import gzip
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPO = HERE.parent / "spatial-annotations"
EXPERIMENTS = REPO / "experiments"
SNAPSHOT = EXPERIMENTS / "drive-comparison/team-runs/qwen-stress-20/snapshot-17/traces.jsonl.gz"
MANIFEST = EXPERIMENTS / "access-controlled-drives/stress-20/manifest.json"
OUT = HERE / "trace-examples"
REVISION = "cb920cb254125c0b887d9c80295d63c46c2f762a"
ARMS = ("names-only", "front-only", "all-views")
EXAMPLES = {
    ("qwen3.5:4b", "registered-scene01"): "4b-scene01",
    ("qwen3-vl:8b-instruct", "registered-scene04"): "8b-scene04",
    ("qwen3-vl:2b-instruct", "registered-scene01"): "2b-scene01",
}


def plot_panel(photo, crop, boxes, color):
    # Apply the same crop and scale to the photo and the original pixel coordinates.
    left, top, right, bottom = crop
    panel = photo.crop(crop).resize(((right-left)*2, (bottom-top)*2), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(panel)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 23)
    for key, (x0, y0, x1, y1) in boxes:
        x, y = round((x0-left)*2), round((y0-top)*2)
        rect = (x, y, round((x1-left)*2), round((y1-top)*2))
        draw.rectangle(rect, outline="#11171b", width=6)
        draw.rectangle(rect, outline=color, width=3)
        draw.rectangle((x, y-27, x+25, y), fill="#11171b", outline=color, width=2)
        draw.text((x+4, y-27), key, font=font, fill="white")
    return panel


def export():
    manifest = json.loads(MANIFEST.read_bytes())
    samples = {case: {} for case in EXAMPLES}
    with gzip.open(SNAPSHOT, "rb") as records:
        for number, line in enumerate(records, 1):
            event = json.loads(line)
            if event["repeat"] != 1:
                continue
            key = (event["model"], event["photo"])
            if key in samples:
                assert event["valid"] and event["split"] == "scenes"
                arm = event["arm"]
                assert arm not in samples[key]
                samples[key][arm] = {
                    "arm": arm, "archive_line": number,
                    "line_sha256_including_newline": hashlib.sha256(line).hexdigest(),
                    "input": manifest["inputs"][event["photo"] + "/" + arm],
                    "scores": event["scores"], "response_text": event["reply"]["message"]["content"],
                }

    OUT.mkdir(exist_ok=True)
    for (model, scene), stem in EXAMPLES.items():
        case = manifest["cases"][scene]
        archive, member = case["source"].split("!/")
        with ZipFile(REPO / archive) as images:
            data = images.read(member)
        assert hashlib.sha256(data).hexdigest() == case["photo_sha256"]
        photo = Image.open(io.BytesIO(data)).convert("RGB")
        w, h = photo.size
        responses = [samples[model, scene][arm] for arm in ARMS]
        for record in responses:
            assert record["input"]["images_sha256"][-1] == case["photo_sha256"]
        excerpt = {
            "source": f"https://github.com/ahjcgit/spatial-annotations/blob/{REVISION}/{SNAPSHOT.relative_to(REPO)}",
            "model": model, "photo": scene, "repeat": 1, "photo_size_pixels": [w, h],
            "target": case, "responses": responses,
        }
        (OUT / f"{stem}.json").write_text(json.dumps(excerpt, indent=2, ensure_ascii=False) + "\n")
        if stem == "2b-scene01":
            continue
        crop = (65, 235, 416, 507) if stem == "4b-scene01" else (115, 235, 382, 526)
        truth = [(ref["truth"], ref["box"]) for ref in case["truth"]["refs"]]
        panels = [("truth", truth)] if stem == "4b-scene01" else []
        for record in responses:
            if stem == "8b-scene04" and record["arm"] == "names-only":
                continue
            boxes = []
            for detection in json.loads(record["response_text"])["detections"]:
                x0, y0, x1, y1 = detection["bbox_1000"]
                boxes.append((detection["alias"], (x0*w/1000, y0*h/1000, x1*w/1000, y1*h/1000)))
            panels.append((record["arm"], boxes))
        for arm, boxes in panels:
            color = "#86f6e3" if arm == "truth" else "#ffce6b"
            plot_panel(photo, crop, boxes, color).save(OUT / f"{stem}-{arm}.webp", quality=86)


if __name__ == "__main__":
    export()
