# Project Swallow: coding-agent instructions

## Goal and current state
Build a complete, playable, open-source reconstruction of Ace Combat 3: Electrosphere for modern PCs. Preserve the Japanese gameplay and branching campaign, with enhanced artwork and a human-performed English dub. The current implementation is the read-only disc and archive toolchain; a playable game build does not exist yet. Describe the game as the project goal and tooling as its present development stage. The plan for the C engine, and for the other Ace Combat titles that come after AC3, is `docs/reconstruction-plan.md`. Its decisions are open until the owner approves them, and other titles are surveyed only, not reconstructed, until AC3 has one native mission.

## Work contract
- Execute requested repository changes in a tool-enabled coding session. In Claude Projects, the project conversation is a coordinator, not a shell or file editor: delegate a user-requested coding task to one cloud or local coding thread instead of stopping because the coordinator has no tools. One thread for the requested task is allowed; do not start unrelated cloud sessions, parallel threads, or extra agents without an explicit request.
- For work on the owner's Windows machine, use `G:\Project-Swallow` for the checkout and keep temporary disc, LFS, verification data, extracts, reports, and scratch files on `G:`; do not stage project data on `C:`. Point `TEMP`/`TMP` at `G:\ProjectSwallow-data\tmp` and use `G:\ProjectSwallow-data\tmp\scratch` for agent scratch scripts. A hosted cloud thread has no access to that `G:` drive: it may work on checked-in source, documentation, metadata, and disc-free synthetic tests, but must not claim access to local reference files, download or extract game images into its sandbox, or bypass these local data boundaries. If a task requires reference discs, an emulator, or other files on `G:`, use an owner-authorized local thread with the appropriate folder connected.
- The planned game engine is written in C (owner direction, 2026-10-13). Python is for offline tooling only (disc, archive, and validation tools) and stays minimal outside that role. Specific runtime libraries and decompilation-output choices still need measured evidence and owner approval.
- Keep each task bounded: inspect evidence, implement one interface, add synthetic tests, run them, and report exact results and unresolved questions.
- Start from `docs/disc-inventory.md` and the checked-in metadata reports. Disc identity is content-addressed; never infer it from the filename alone.
- Read ISO file extents. Do not hard-code LBAs, file sizes, or disc-specific asset numbers in parsers.
- Shared byte-identical archive/executable content does not prove all game behavior is shared or that a native port is already solved.
- Do not silently read MODE2 Form 2 media as 2048-byte Form 1 data. The current file-hashing API explicitly skips it; XA support is a separate task.
- Preserve original flight behavior as the reference. Do not replace it with generic flight-simulator physics or select an entire engine stack without measured evidence and project approval.
- Never mark an unknown format field as decoded without validation. Record hypotheses and counterexamples.
- This source repository is public. Keep archives, LFS pointers, images, extracts, game-derived code, raw captures, saves and recordings outside this checkout. Use the separate private collection for verified archives. Read inputs without modifying them. Only reviewed metadata belongs under `discs/`. See `discs/README.md`.
- Run `python scripts/check_public_files.py` against the staged files before sharing changes. Inspect the diff for private data, credentials and generated code.
- Voices are performed by the project team; voice cloning is not part of the current scope.

## Check before finishing
```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
On PowerShell set `$env:PYTHONPATH = "src"` first. Tests must run without discs, emulators, network access, paid models, or GPU hardware.

Report implemented features separately from planned features. A passing local test suite is not a GitHub Actions run and not emulator boot validation.
