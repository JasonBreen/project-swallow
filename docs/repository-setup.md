# Repository setup provenance

[Project Swallow](https://github.com/JasonBreen/project-swallow) is public.
The [reference inventory](../discs/README.md) describes the inputs held
separately. Use a fresh clone after the archive cleanup. Migrate any local
edits as reviewed patches to avoid bringing back old archive history.
Never push an old clone, mirror, backup or tag into the cleaned repository.

## Historical setup on 2026-10-12

The original working checkout was `G:\Project-Swallow`, per the owner's instruction to
keep this project off `C:`. Setup materials were in `G:\ProjectSwallow-setup`.

## Recovered work

The setup continued the earlier chats **Make AC3 English Available** and
**Plan Project Milestone**. The existing
`project-swallow-private-github-setup.zip` was downloaded from the original
chat, rather than recreating the toolkit from conversation summaries.
The package's publisher was inspected and run in `--check-only` mode:
all 34 starter files matched its SHA256 manifest, and all 28 synthetic tests
passed on Windows with Python 3.12.10.

The first commit preserved the original starter. Early work used Git LFS
for supplied archives. The public history cleanup removes those pointers
while preserving the original source and verification reports.

At v0.3.0 the tools read the BPH index and the Japanese BIN fingerprints
matched the recovered reports. See [BPH validation](bph-validation.md).
The historical [Linux checks](validation.md) covered initial packaging.
Assess current Windows tests, GitHub Actions and emulator results separately.
