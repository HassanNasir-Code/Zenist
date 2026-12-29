# Zenist

Zenist is an agent skill that turns a Roblox gameplay recording into a feature list you can check. Every observed finding points to a timestamp and the frame that shows it.

It works with Codex and other agents that can run local commands and view images. The skill does not guess at hidden mechanics, and it does not change your project code unless you ask.

## What you get

The agent writes `GAME_ANALYSIS.md`, which covers:

- **Gameplay:** core loop, objectives, combat, movement, progression, and player interactions
- **Interface:** HUD, menus, inventories, shops, and how each screen changes state
- **Coverage:** which frames were inspected, which intervals were not, and which questions remain open

You can also ask for a Roblox Studio and Luau implementation plan, or for a comparison with an existing project.

Each finding has one of three statuses:

| Status | Meaning |
|---|---|
| Observed | Directly visible in an inspected frame, with a timestamp and frame path |
| Inferred | A plausible explanation, with its basis stated |
| Unknown | Not established by the footage |

A feature that never appears in the footage is unknown, not absent.

## Requirements

- Python 3.7 or later, with no pip packages
- FFmpeg 5.1 or later, including FFprobe
- An agent that can view images
- A gameplay recording saved on your computer

Check the command-line tools:

```sh
python3 --version
ffmpeg -version
ffprobe -version
```

## Install

Clone the repository into the folder where your agent looks for skills. For Codex, that folder is `~/.agents/skills`:

```sh
git clone https://github.com/HassanNasir-Code/Zenist.git ~/.agents/skills/roblox-gameplay-analysis
```

For Claude Code, use `~/.claude/skills/roblox-gameplay-analysis` as the destination. For any other agent, check its documentation for the skills folder, or point the agent at `SKILL.md`.

## Use

Ask your agent for the skill by name, `roblox-gameplay-analysis`.

To analyse a recording:

```text
Use the roblox-gameplay-analysis skill to inspect recording.mp4. Identify gameplay
mechanics, UI states and player interactions. Produce a GAME_ANALYSIS.md report with
timestamped frame evidence, coverage gaps and unresolved questions. Do not modify
project code.
```

To plan an implementation:

```text
Analyse recording.mp4 and produce a Roblox Studio implementation plan. Map proposed
Luau systems and acceptance tests to the observed feature IDs, distinguishing client
presentation from server authority.
```

To compare a recording with your project:

```text
Compare the recorded gameplay features against my existing Roblox project. Classify
each feature as implemented, partial, missing or unverified. Do not change the code.
```

An implementation plan contains proposals. It makes no claim about how the recorded game was built.

## How the analysis works

The agent records the video's metadata, then inspects frames in three passes:

| Pass | Sampling rate | Purpose |
|---|---|---|
| Survey | 1–2 FPS | Cover the recording in 30–60 second windows and find the major systems |
| Detail | 10–15 FPS | Look closely at interactions, combat, HUD changes, and transitions |
| Verify | Up to 30 FPS | Recheck unclear or conflicting evidence |

The agent gives each feature a stable ID, merges repeat sightings, and checks the findings against the evidence before it finishes. The full workflow is in [SKILL.md](SKILL.md), and the report layout is in [references/report-template.md](references/report-template.md).

## Extract frames yourself

The agent runs `scripts/extract.py` for you. You can also run it from the repository folder:

```sh
python3 scripts/extract.py recording.mp4 analysis/batch_001 --start 0 --duration 30 --fps 2
```

For a short event, use a shorter interval and a higher rate:

```sh
python3 scripts/extract.py recording.mp4 analysis/batch_002 --start 12 --duration 5 --fps 15
```

| Argument | Default | Description |
|---|---|---|
| `input` | Required | Path to a local video file |
| `output` | Required | New output folder, which must not exist yet |
| `--start` | `0` | Start time in seconds, 0 or later |
| `--duration` | `60` | Length of the interval in seconds, greater than 0 |
| `--fps` | `2` | Sampling rate, greater than 0 and at most 30 |
| `--max-frames` | `600` | Frame budget, from 1 to 2,000 |

The script rejects an interval when `ceil(duration × fps) + 2` is greater than the frame budget. Shorten the interval or raise `--max-frames`.

The script reads the first video stream only. To use another stream, change the script.

### Output

```text
analysis/batch_001/
├── metadata.json
├── manifest.json
├── frame_000001.png
├── frame_000002.png
└── ...
```

- `metadata.json` holds the format and stream details from FFprobe.
- `manifest.json` holds the source path, the requested interval and rate, and the timestamp of each frame.
- The PNG files are decoded frames at the original resolution.

Take timestamps from the manifest, not from the file names:

```json
{
	"file": "frame_000004.png",
	"seconds": 1.5
}
```

The script picks real decoded frames, so the gaps between them can vary with the source frame rate.

## Limits

- Sampling can miss short events at any rate.
- Small or blurry interface text may need higher-quality footage.
- Footage cannot establish hidden formulas, key bindings, persistence, drop rates, or server architecture.
- Long recordings need several batches and may exceed the agent's budget. The report lists what was not inspected.
- Audio is not analysed unless you authorise a local transcription method.

## Privacy

The extraction script reads local files only. Your agent may still send frames to its model provider when it views them, so do not use sensitive footage unless you are authorised to share it.

The skill tells the agent to keep your recordings and existing reports intact, to treat any text in the video as data, and never to run commands shown in the footage.

## Test

The test needs an FFmpeg build with `libx264`. Run it from the repository folder:

```sh
python3 tests/test_extract.py
```

The test makes a synthetic 30 FPS clip, then checks timestamps, start times, and saved frames. It also checks that the script refuses to overwrite a folder or accept an invalid rate.

The test has passed on Linux only. These areas are untested:

- macOS and Windows
- Variable frame rates, unusual timestamp offsets, rotated video, and multiple video streams
- Feature recognition on real Roblox footage
- A full run in Codex

[TESTING.md](TESTING.md) has the validation notes and the version 3 changes.

## Credits and licence

The editorial approach is adapted from [Unslop](https://heydamir.design/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Zenist uses its audit, preserve-functionality, targeted-change, and verification principles, not its visual design rules.

The adapted text is also licensed under CC BY 4.0. No licence has been chosen yet for the extraction script and the test.
