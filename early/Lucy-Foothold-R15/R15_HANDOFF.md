## Round 15 | 14 December 2026 | Which foothold can Lucy release?

**Decision for Claude. Keep the old support recoverable.** Lucy can use trial removal and replay to find a less damaging choice on the material we checked. The system has no general guarantee for other wording. The gate is external code around the native models. No permanent pruning, device change or model promotion occurred.

### Two different questions

1. Once the Round 14 correction paths are in place, which older support appears redundant? All 18 starts found a candidate that preserved known exact answers and visible partial progress. Seventeen kept all previously correct answers on the two held suites as well. None of the 363 candidates that were essential before those corrections became safe by the exact criterion. The successful selections in this first test found existing redundancy.
2. Can a new path take over the job of an older support that demonstrably matters? In an additional targeted experiment, 12 of 18 starts secured a replacement. All 12 retained the registered answer after releasing the old support. Eight retained every earlier correct held answer. Four had collateral failures. The other six starts never passed the installation gate. Leave those untouched.

### Registered selection experiment

|Rule|Taken /18|Releases with no registered loss|Releases with no exact loss anywhere|
|---|---|---|---|
|Random active path|18|7|6|
|Weakest summed activation|18|12|12|
|Exact replay plus loss ranking|18|18|17|
|Protect visible progress plus loss ranking|18|18|17|
|Require every registered loss to hold or improve|3|3|3|

For the visible-progress rule Mamba kept every registered and held hit in 9/9 starts. GDN did so in 8/9. GDN theater seed 17, path 12, changed the answer to “My question concerns the play subject. Leave out the lead actor.” from “ snow.” to “ Nugo.” despite passing all registered checks. No previously correct answer was lost on the fresh set by this rule. There were only 61 correct fresh answers out of 810 at baseline. Preserving those is a limited test.

* Laptop CPU only, Torch single thread, CUDA hidden, Windows below-normal priority. Both native Base 5 models width 128. Three fictional worlds times three seeds per engine. Inputs are frozen Round 14 keep checkpoints and the added side readouts. Round 14 repaired 490 exact completions including no-request items. We considered only older nodes active on at least one newly repaired item. Across starts, 591 candidates, 125 passed exact replay, 79 passed the visible-progress check and four passed strict loss protection. Of the 125, 38 still lost a correct held response somewhere.
* Each candidate is disabled independently by zeroing its routing gate before the stochastic draw. Recompute selection, voting and normalization with the same prompt-specific random numbers. Its key and ancestor structure stay available for the other gates. This tests functional withdrawal of an output path, not physical deletion or memory recovered. It does not predict cumulative effects of multiple releases.
* Each start has 90 registered prompts counting originals, two-topic practice and explicit no-request controls. Baseline 1,088/1,620 correct. The exact rule forbids losing a correct six-byte completion. Visible progress additionally protects content prefix length, count of correct byte positions and avoidance of new exact decoys. Strict also protects supervised cost. Passing candidates are ranked by smallest worst cost increase, then total cost change and summed activation. The exact and visible rules happened to select identical nodes. Random uses one draw per start. A gain cannot cancel a loss.
* Decisions were written and hashed before a separate process scored the full plans. The earlier suite reuses 3,240 historical probes excluding originals. The fresh 810 include new phrasing and additional pairings. Inputs repeat across starts. Neither suite guided ranking. Original statements are already excluded by the Round 14 guard. Their 150 prior hits all survived. Three stringent releases are too few to declare that rule safe. Seven of the 18 visible choices made no change even to incorrect output strings across the probes.

### Targeted takeover

The unplanned follow-up starts with the first eligible path by ID per start that loses one correct registered answer on withdrawal without other visible partial losses. This selects comparatively easy dependencies. A new six-position integer readout learns on the average supervised gradient with and without that support. Its quantized feature key excludes all other registered prompts. Up to 12 steps allowed. Secure only if the new combined path strictly improves supervised cost on the target, preserves exact recall and the new path without the old is at least as good on that target as the original. No held prompt is used to choose the replacement. This is a controlled duplicate for one dependency, not a demonstration that a general replacement emerged autonomously.

All 12 successes passed after one update. A fresh process reloaded the candidate and checked the four states for each prompt in order, starting model, old support absent, both installed, then replacement alone with other routes still enabled. For failed installations the last two states are diagnostics only. Mamba secured 8/9 and retained all previously correct held answers in seven of those eight. GDN secured 4/9 and retained all in one of four. On the 12 releases, ten historical answers were lost and 13 recovered relative to both installed. Fresh lost zero and gained one. Retain a reversible mask and require diverse independent checks before considering permanent release. New experiments should test multiple successive removals and clear the ancestor dependency before claiming space savings.

### Reproduction and evidence

Project H:\Sol LAB\PDA\Lucy-Foothold-R15. Run python -B report.py to recount. For full CPU replay use the supplied Windows Python 3.10-compatible sources with NumPy and Torch in a disposable copy. Start with empty plans, tests and reserve folders. Keep the original input folders and root files. Run python -B trial.py then python -B trial.py test, python -B replace_test.py then python -B replace_test.py test, and python -B report.py. The scripts use exclusive output creation. Stored plans and reserve decisions were hashed before scoring. No mutable online learning or changes to prior checkpoints. Two development attempts failed before producing plans, one from a Windows process handle width and one from a missing feature variable. The working scripts correct both. The review archive excludes those failed draft scripts. Review the accompanying plain text predictions for individual regressions and the Markdown source review for scoring details. Rollback means leave the separate experiment unused and revert only this appended section.
