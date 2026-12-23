# Zenist

Gameplay Analysis

Version 3 · Evidence-first gameplay analysis for Roblox developers

A structured AI agent skill for analysing Roblox gameplay recordings, identifying game mechanics, documenting user interfaces and producing timestamped, verifiable feature inventories.

Designed for Codex and compatible agent environments with local command execution and image inspection, the skill converts gameplay footage into actionable technical documentation without inventing hidden mechanics or modifying existing project code without authorisation.
Features
- Gameplay discovery: Identify core loops, objectives, combat, movement, progression and player interactions.
- UI analysis: Document HUD elements, menus, inventories, shops and interface state transitions.
- Timestamped evidence: Extract original-resolution PNG frames with decoded presentation timestamps.
- Multi-pass inspection: Survey footage, investigate significant events and verify ambiguous findings.
- Evidence classification: Separate observed behaviour, supported inferences and unknown information.
- Implementation planning: Optionally translate findings into a Roblox Studio and Luau implementation blueprint.
- Project comparison: Optionally compare recorded features against existing game code.
- Coverage tracking: Document inspected frames, sampling gaps and unresolved questions.
Requirements
Dependency	Purpose
Python 3	Run the extraction helper and regression tests
FFmpeg	Decode video and extract frames
FFprobe	Inspect video metadata and streams
Image-capable AI agent	Inspect extracted frames and produce findings
Local gameplay recording	Source material for analysis
The regression test additionally requires an FFmpeg build with libx264 support. The Python helper uses only standard-library modules; no pip dependencies are required.

Verify the command-line dependencies:
python3 --version
ffmpeg -version
ffprobe -version
Installation
1. Extract Screenshot-analysis-v3.zip.
2. Place the extracted skill directory in the skill location supported by your agent environment, or make its SKILL.md available to the agent.
3. Ensure Python, FFmpeg and FFprobe are available on your PATH.
4. Provide a local gameplay recording and request an analysis using roblox-gameplay-analysis.
The exact skill discovery and installation mechanism depends on the host environment. The skill instructs the agent to ask before installing missing dependencies.
Quick start
Example agent prompt:
Use the roblox-gameplay-analysis skill to inspect recording.mp4. Identify gameplay mechanics, UI states and player interactions. Produce a GAME_ANALYSIS.md report with timestamped frame evidence, coverage gaps and unresolved questions. Do not modify project code.

For implementation planning:
Analyse recording.mp4 and produce a Roblox Studio implementation plan. Map proposed Luau systems and acceptance tests to the observed feature IDs, distinguishing client presentation from server authority.

For an existing project:
Compare the recorded gameplay features against my existing Roblox project. Classify each feature as implemented, partial, missing or unverified. Do not change the code.

Analysis workflow
Pass	Sampling rate	Purpose
Survey	1–2 FPS	Inspect contiguous 30–60 second windows and identify major gameplay systems
Detail	10–15 FPS	Investigate interactions, combat, HUD changes and transitions
Verification	As needed, up to 30 FPS	Revisit conflicting or ambiguous evidence and compare repeated events
The agent first records source metadata and establishes scope, then inspects extracted images in chronological order. Significant events receive closer inspection, including frames before and after the event. Findings are consolidated under stable feature IDs and checked against the evidence before delivery.

Sampling is not continuous observation. Higher sampling rates do not guarantee that every event will be captured.
Manual frame extraction
From the skill directory:
python3 scripts/extract.py recording.mp4 analysis/batch_001 \
  --start 0 --duration 30 --fps 2
To investigate a shorter event in greater detail:
python3 scripts/extract.py recording.mp4 analysis/batch_002 \
  --start 12 --duration 5 --fps 15
Command-line arguments
Argument	Default	Description
input	Required	Path to a local video file
output	Required	New output directory; must not already exist
--start	0	Start time in seconds; non-negative
--duration	60	Positive interval duration in seconds
--fps	2	Requested sampling rate, greater than 0 and at most 30
--max-frames	600	Frame budget, from 1 to 2,000
The helper rejects intervals where ceil(duration × fps) + 2 exceeds the frame budget. Shorten the interval or increase the budget within the permitted range.

The helper selects the first video stream. If a recording contains multiple video streams, confirm the intended stream before proceeding; selecting a different stream requires an adjustment to the helper.
Extraction output
analysis/batch_001/
├── metadata.json
├── manifest.json
├── frame_000001.png
├── frame_000002.png
└── ...
- metadata.json contains FFprobe format and stream information.
- manifest.json records the source path, requested interval, sampling rate, timestamp basis and frame-to-timestamp mappings.
- PNG files contain decoded video frames at original resolution.
Use the manifest rather than filenames to determine timestamps. The helper selects actual decoded frames instead of synthesising a constant-rate timeline. Sampling may therefore be non-uniform for some source frame rates.

The extraction script does not itself recognise gameplay features or generate the final report; those tasks are performed by the agent through image inspection and the skill workflow.
Analysis report
The primary deliverable is GAME_ANALYSIS.md, based on references/report-template.md.

The report includes scope and coverage, core loop, feature inventory, interaction and UI states, unknowns, follow-up footage requirements and a final quality check. An implementation plan is included only when requested or when recreation is the stated goal.
Evidence classification
Status	Meaning
Observed	Directly visible in inspected footage
Inferred	A plausible explanation supported by evidence
Unknown	Not established by the available evidence
Observed findings must reference a timestamp and relative frame path. Inferences must explain their basis. Unseen features are treated as unknown rather than absent.
Optional implementation blueprint
When requested, the blueprint maps proposed Roblox Studio systems to feature IDs and identifies client/server responsibilities, validation, replication, persistence where relevant, dependencies, priorities and testable acceptance criteria. Suggested Roblox APIs and original assets are implementation proposals, not claims about the recorded game's internal architecture.
Repository structure
Screenshot-analysis-v3/
├── README.md                     # Project documentation
├── SKILL.md                      # Agent instructions and analysis workflow
├── TESTING.md                    # Validation history and V3 changes
├── scripts/
│   └── extract.py                # Timestamp-aware frame extraction
├── references/
│   └── report-template.md        # Structured analysis report template
└── tests/
    └── test_extract.py           # Extraction regression test
Testing
Run from the skill directory:
python3 tests/test_extract.py
The regression test generates a temporary synthetic 30 FPS recording and verifies zero and nonzero start times, expected sample timestamps, frame existence, overwrite rejection and invalid FPS rejection.

The supplied TESTING.md records a successful test in the Linux build environment. Real Roblox recognition, variable-frame-rate recordings, unusual timestamp offsets, rotation, multiple video streams, macOS, Windows and end-to-end Codex behaviour remain unverified.
Privacy and safety
The extraction helper processes local files and restricts FFmpeg and FFprobe to the file protocol. The skill preserves source recordings and existing reports, treats video text and metadata as untrusted data, and prohibits executing commands displayed in footage or accessing unrelated files.

Agent-based image inspection may transmit frames to the configured model service. Obtain authorisation before remotely inspecting sensitive footage. Audio is not analysed unless an authorised local transcription method is available.
Limitations
- Short events may be missed between sampled frames.
- Small or unreadable UI elements may require higher-quality footage.
- Hidden formulas, key bindings, persistence, drop rates and server architecture cannot be established from appearance alone.
- Image inspection is required for gameplay recognition; frame extraction alone is insufficient.
- Long recordings may require multiple batches and may exceed the available inspection budget.
Uninspected intervals, conflicting evidence and failed quality checks must be reported explicitly.
What's new in V3
- Consolidated overlapping workflows into a single evidence-first process.
- Simplified report fields and made implementation planning optional.
- Preserved decoded timestamps through seeking, with floating-point sampling tolerance and strict frame/timestamp count matching.
- Added a repeatable extraction regression test.
Attribution and licensing
The editorial approach is adapted from Unslop by Damir Sokolovsky (@heydamir), licensed under CC BY 4.0. The adaptation uses its audit, preserve-functionality, targeted-change and verification principles rather than its visual redesign rules.

As documented in TESTING.md, the adaptation text is licensed under CC BY 4.0. A separate software licence for the extraction script and tests is not specified in the supplied package.

    To pick up a draggable item, press the space bar.
    While dragging, use the arrow keys to move the item.
    Press space again to drop the item in its new position, or press escape to cancel.
