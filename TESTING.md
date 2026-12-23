# V3 validation

Run `python3 tests/test_extract.py` with FFmpeg, FFprobe and an FFmpeg build supporting libx264. The test creates a temporary synthetic 30 FPS clip and checks zero and nonzero start times, exact expected sample timestamps, frame existence, overwrite rejection and invalid FPS rejection.

The test passed in the Linux build environment. Real Roblox recognition, variable frame rate, unusual timestamp offsets, rotation, multiple video streams, macOS/Windows and end-to-end Codex behavior remain unverified. Sampling can miss short events. The helper selects decoded frames at or after the requested sampling interval; it does not guarantee uniform sampling for arbitrary source rates.

## Changes
- Replaced overlapping workflows with one evidence-first process.
- Removed repetitive report fields and mandatory implementation plans when only feature discovery is requested.
- Preserved decoded timestamps through seeking; added tolerance for floating-point sampling comparisons and strict frame/timestamp count matching.
- Added a repeatable regression test.

Editorial approach adapted from Unslop by Damir Sokolovsky (@heydamir), CC BY 4.0, https://heydamir.design/unslop. The original is a UI redesign skill; its visual rules are not applied to this analysis tool. This adaptation uses its audit, preserve-functionality, targeted-change and verification principles. Adaptation text is CC BY 4.0.
