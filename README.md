# LucyWEST local memory research

Twenty-one rounds of CPU-only, isolated-copy research into continual local memory for small
recurrent language models (Gated DeltaNet and Mamba backbones): selective branch growth,
sleep-time consolidation, cross-session persistence, content-addressed placement, and
activity-driven specialization — each round reporting honest negative and mixed results
alongside positive ones, with reproduction instructions and frozen evidence for every claim.

No production promotion has occurred for any round in this set. Every report states its own
holes, controls, and what would falsify it. Large trained-state binaries (checkpoints, .npz
weight files) are intentionally excluded from this repository; only the reports, scripts, and
small evidence files (configs, logs, hashes) are included.

Start with `00-START-HERE-CLAUDE.md`, then `01-DESIGN.md` through `05-RESTORE.md`. Individual
round reports are under `Lucy-R17/` through `Lucy-R21/` and `early/`.
