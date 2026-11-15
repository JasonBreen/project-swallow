# Claude Code entry point — Project Swallow

Read [AGENTS.md](AGENTS.md) before changing files. It is the repository's work contract; use [docs/reconstruction-plan.md](docs/reconstruction-plan.md) for the approved/working design and [docs/disc-inventory.md](docs/disc-inventory.md) for reference evidence.

## Work in a tool-enabled thread

- In Claude Projects, the main project conversation is the **coordinator**, not the coding shell. For user-requested repository inspection, changes, or testing, start or reuse **one** Claude Code coding thread with repository access; do not mistake the coordinator's lack of tools for a repository defect. Do not create extra parallel threads or subagents without an explicit request.
- Cloud project threads load this `CLAUDE.md`, but they **do not** load project-repository `.claude/settings.json` permissions, `.mcp.json` servers, or local-machine tools. Their tool access comes from Claude's thread environment and account connectors. Do not invent a tool or imply a repository setting can provision one.
- In a coding thread, verify the available tools and repository checkout, then inspect the branch and working-tree state before edits. Preserve existing work and current branch intent. If the **thread itself** has no file/shell tools, a repository clone fails, or a permission prompt is blocked, identify that exact external limitation rather than guessing at a code fix. Ask for a properly provisioned or locally connected thread.

## Where work can run

- **Local Windows thread:** checkout at `G:\Project-Swallow`; keep reference discs, LFS working data, extracts, verification output, scratch data, and `TEMP`/`TMP` on `G:` per `AGENTS.md`. Do not move these to `C:`.
- **Cloud thread:** work only on repository source, committed non-binary metadata, documentation, and disc-free synthetic tests. The owner's `G:` files and emulators are **not** mounted in the cloud. Do not fetch, unpack, copy, or claim to inspect local disc images there.
- When a task requires `G:` reference images, emulators, or other local-only dependencies, request **Work locally** via Claude Code Remote Control with the owner's authorized folder. Do not silently replace local evidence with invented data.

## Development and validation

- Project aim: reconstruct *Ace Combat 3: Electrosphere* in C. The existing Python modules are offline disc/archive/validation tools, not a playable native engine.
- For bounded changes, inspect the relevant implementation, write regression tests, then use the disc-free suite when a terminal is available:

  ```bash
  PYTHONPATH=src python -m unittest discover -s tests -v
  ```

  On Windows PowerShell set `$env:PYTHONPATH = "src"` before running `python -m unittest discover -s tests -v`.
- Report exactly which files changed, which checks really ran, and what remains unverified. Do not claim a passing test, a local-disc inspection, or a playable build without evidence.
