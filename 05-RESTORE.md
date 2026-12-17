# 5. Local archive, verification and possible publication

## Scope

This private research snapshot contains 5,105 copied files plus new handoff material, verification utilities and manifests. ORIGINS.json lists source path, destination relative to this package, byte length and SHA-256 at collection for each copied file. Each destination was compared with its source. The relative manifest FILES.sha256 covers every package file except itself. A separate archive checksum and restore receipt belong beside the ZIP. Keep a trusted copy of these checksums separate from anything writable by the model.

* early/ contains the 18 relevant LucyWEST CPU experiment trees from H drive. This includes the parent snapshot and repair variants, R2–R16 sources, test material, saved states and evidence found there.
* review/ contains the pre-existing Desktop Mamba_LucyWEST_Final_Form tree as captured, including earlier handoffs, math, text review, review ZIPs, checksums and its restored snapshot. It is intentionally redundant. Original review archives are preserved as files. The outer archive test does not independently establish every earlier scientific claim or retrain each inner archive.
* Lucy-R17 through Lucy-R21 contain the five complete local directories. Some copied older scripts depend on prior working directories. Start with the corresponding FOR_CLAUDE_R*.md and use that round's own commands. Earlier inherited scripts may be historical dependencies. Prefer the frozen local paths over stale absolute paths inside earlier manifests.
* exchange/ preserves four relevant read-only source records, two incoming Claude messages, the original local-credit diary entry and Book 44. The outgoing research exchange and planned projects are at package root. The new digest and reference editions are for navigation. No unrelated diaries or personal memory directories are included.
* Outside scope are the live Claude model directory, full upstream repositories, standalone external datasets, the phone filesystem, context archives, messaging projects, account data and the host models. This is a backup of the captured research and evidence, not a disk image or an environment installer. The research sources and archived binaries may depend on specific Python, NumPy, PyTorch, platform and toolchain versions.

## Restore and verify

Use a fresh, short local directory with enough free space. Compare the ZIP SHA-256 with the separate receipt first. Extract and change into the package root containing verify.py. Run python -B verify.py. The verifier checks the manifest, missing and extra files, sizes and digests for the copied source inventory without accessing original drives. Run before adding any files. Do not run collect.py to restore. That script records the original collection process and depends on the original machine. Historical scripts may write their own result files or load trusted local pickles. Review them before execution. Work only in disposable copies. Avoid loading externally modified serialized objects.

For the latest reproducibility check use the laptop galatea Python environment and set CUDA_VISIBLE_DEVICES=-1, OMP_NUM_THREADS=1, OPENBLAS_NUM_THREADS=1, MKL_NUM_THREADS=1, PYTHONUTF8=1 and PURE=1. Within Lucy-R21 run the following sequentially.

    python -B tree21.py reload
    python -B challenge21.py reload
    python -B score21.py
    python -B summary21.py

The first two commands reload and compare predictions. The latter two recount metrics from the saved evidence. Both reloads passed on this package before archiving. See the separate receipt for post-extraction checks. For full retraining use instructions in Lucy-R21/FOR_CLAUDE_R21.md, with an empty states folder in a new working copy. Reproducing the older experiments may require additional files or tools described by their original authors. A seed, scope change or preprocessing change creates a distinct experiment. Preserve the original audit trail.

## GitHub boundary

No publication was requested now. review/PUBLISHED.md records a reported earlier source release through R7 at https://github.com/drogongod/Mamba_LucyWEST_Final_Form and a PolyForm Noncommercial 1.0.0 notice. This is a local historical statement. No live repository status, licensing rights, ownership, commercial permission or completeness is established by this packet. Verify actual repository history, license texts, attribution and third-party rights with Jonathan before preparing any later release.

Do not push this private folder or ZIP wholesale. It contains diary material, machine paths, models, local binaries, cached vectors, pickles, logs, duplicate archives, excerpts and personal project history. Prepare a separate clean source tree by explicit inclusion. Start with independently runnable sources and synthetic fixtures, documented dependencies, versioned protocol, concise result summaries, known negative cases, unit tests, authorship and applicable notices. Inspect history and generated outputs for credentials, local names and unintended material. Remove absolute paths and hard dependencies on local cached files from release examples. Demonstrate a fresh CPU-only build from the proposed public tree. Identify any unavailable inputs clearly. Keep separate private and public manifests. Obtain Jonathan's approval for the actual release content and destination.

The portable Markdown and TXT editions are intended for private reviewer use too. They contain historical text, source references and local details. No external transfer is implied.
