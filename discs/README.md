# Reference discs

The public source tree contains this guide and one manifest. All archive
paths in the manifest identify inputs in a separate private collection.
Cloning the source or running its tests requires no archive access.

## Input fingerprints

Use [manifest.json](manifest.json) for the four AC3 references and
the supplied ACECOMBAT package. Check the complete size and SHA-256 of
each input before use.

| Input | Archive | Compressed bytes |
|---|---|---:|
| English v0.9b3-labeled Disc 1 | `english-v0.9b3/Ace Combat 3 Electrosphere (English v0.9b3)[Disc 1].tar.bz2` | 451,360,415 |
| English v0.9b3-labeled Disc 2 | `english-v0.9b3/Ace Combat 3 Electrosphere (English v0.9b3)[Disc 2].tar.bz2` | 459,268,683 |
| Japanese Disc 1 | `japanese/Ace Combat 3 - Electrosphere (Japan) (Disc 1).7z` | 377,176,022 |
| Japanese Disc 2 | `japanese/Ace Combat 3 - Electrosphere (Japan) (Disc 2).7z` | 380,185,348 |
| Supplied ACECOMBAT image | `acecombat/game.tar.bz2` | 430,813,836 |

The v0.9b3 description remains a source label, not independently verified
translation authorship or release identity.

The supplied Japanese BINs match the earlier `jp1`/`jp2` reports by size, MD5,
SHA-1, and SHA-256. This establishes the same baseline, not an independent
Redump database certification. The complete original 7z archives include a
`readme.html` member, preserved without execution. Their CUE descriptors still
refer to older BIN filenames; read the BIN directly for these tools.

`acecombat/game.tar.bz2` is a separate supplied image. Its volume id is
`ACECOMBAT`, and it is not one of the four Electrosphere baselines. The archive
holds the original `game.BIN` and `game.CUE` bytes. The CUE `FILE` entry names
`ACECOMBAT.BIN`, which is not the archived BIN filename. Read `game.BIN` directly.

## Local analysis

Keep inputs, extracts and captures outside the source checkout. On the
owner's Windows system, use separate folders under `G:\ProjectSwallow-data`.
Start with an extracted BIN whose full hash matches the relevant manifest.
For example, from the source checkout with the Japanese Disc 1 BIN in
the local directory shown below, run the following commands.

```powershell
$env:PYTHONPATH = 'src'
$image = 'G:\ProjectSwallow-data\japanese-disc1\Ace Combat 3 - Electrosphere (Japan) (Disc 1).bin'
Get-FileHash -Algorithm SHA256 -LiteralPath $image
python -m swallow_tools $image --hash --file-hashes --json
python -m swallow_tools.bph $image --json
```

Before sharing changes, review the staged diff and run
`python scripts/check_public_files.py`. This checks indexed paths and small
blobs for private filenames and LFS pointers. Review the contents of any
new reports separately for private data.

## License scope

The project's MIT license applies to its original tools, tests, and
documentation. It does not relicense the game, translation, or other
third-party material contained in these archives.
