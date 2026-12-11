# Project 10 · Team contributions

The roles below follow the team's final presentation. [Final deck, slide 18](https://ahjcgit.github.io/SmartGlassProject/presentation.pdf#page=18)

| Team member | Contribution |
|---|---|
| Alex Chang | Designed and implemented the object-to-authorized-label system and tested the integrated pipeline. The deliverables include the authenticated drive study, Android and browser interfaces, and paired Alice/Bob verification. |
| Thai Nguyen | Developed backend improvements and tested vision-language models. Contributed the 75-request Qwen3-VL 8B vLLM pilot and the separate 2,580-call, 20-pass vLLM stress run, including its scorer and raw replies. [20-pass contribution](https://github.com/ahjcgit/spatial-annotations/commit/3cd4a317d200305e7a2532dce2c7b8774c7fa21d) · [Contributor commit](https://github.com/ahjcgit/spatial-annotations/commit/171134f50b52c6845287465fb03acf042fefa116) |
| Ryan Zdral | Tested vision-language models, validated experimental results and analyzed the recognition comparisons reported in the final presentation. |

## Reused components

The team supplied the object registry, capture protocol, reference gallery, per-wearer study, scoring and report. The project uses the RayNeo X3 Pro camera and display, Android Camera2, ZXing for markers, FastAPI and SQLAlchemy for the service, and SQLite for persistence. SIFT supplies feature matches. NanoDet and YOLOX-S supply detection proposals, and a pretrained SqueezeNet embedding matches the crops to reference drives. Astra, Sol and Qwen provide pretrained inference. The team did not train these models.

Original application code carries an MIT license. External libraries, model weights and SDKs retain their own terms. The application keeps third-party notices and the vendored detector licenses. [Application license](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/LICENSE) · [Dependency and hardware credits](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/THIRD_PARTY_NOTICES.md) · [SqueezeNet and detector provenance](https://github.com/ahjcgit/spatial-annotations/blob/cb920cb254125c0b887d9c80295d63c46c2f762a/experiments/drive-comparison/README.md)
