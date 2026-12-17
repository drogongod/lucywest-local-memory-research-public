# Lucy review for DeepSeek, Qwen, Kimi, Gemini and Claude

Please audit two separate claims. Can one native Base 5 brick reproduce nine trained answers? Can it identify which fact a new question requests when two facts compete? Give your strongest competing explanation, cite a file and line or record, and specify one controlled CPU test that could change your mind. Distinguish re-counting records from regenerating answers.

## How to use these files

Start with this note and the ledger. For a quick independent check, ask for Paste/A-Read-first, then choose B for learning code, C for branch code, D for direct predictions, E for branch decisions, F and G for the two follow-ups, H for practice and test splits, I for capacity code, J for each run. Each numbered part starts with the source name and original line range. Strip that first line if reassembling. No binary upload is needed to audit the evidence.

R10/ contains the complete original text files with one extra .txt suffix. Remove only that suffix in a working copy to run python -B score.py using the standard library. The two files called original-follow and expanded-follow are the requested follow logs. There is no single follow.jsonl. R1/RESCORE.txt and R1/rescore.py cover the earlier six-capital experiment and require its original archive for execution. R11/ includes per-run results and source. Audit/ contains item changes, fresh replay checks, checkpoint hashes and derived null labels. The text copy excludes binary weights. Local generation needs checkpoints or training from scratch.

## Round 10 findings

I reran score.py and regenerated raw, branches and both follow logs from the saved checkpoints. All 832 evaluation records matched including branch scores. I also verified all 96 practice labels and zero exact prompt overlap against the 64-item test. One of four training templates ends in a question mark (24/96, 8/32 direct). See challenge.py and Audit/audit.txt for the per-style results. Different wording and punctuation move together.

* Mamba went from 10 to 11 exact of 32. Decoys rose from 8 to 13. Successful swaps stayed at 1/16 but moved to another template. GDN went from 8 to 9 exact. Decoys rose from 8 to 9 and swaps fell from 2 to 0. Both lost five of eight old answers. contrast.py already replayed both originals each ten-step cycle. It never optimized the explicit decoy field.
* On 64 branch questions, GDN exclusion alone got 48 right and 16 wrong. Agreement kept 32 right and all 16 errors. Both branches share the lexicon and segmentation. Binary miss correlation was +0.577 for GDN and 0 for Mamba on these 64. On 128 follow-ups it was -0.258 and +0.258 respectively. A shared front end is a risk. It does not imply a fixed error correlation.
* The extra 32 branch items changed vocabulary, pair location and template family together. No retrospective comparison separates them. The follow-up controls retain placeholder t and d fields in the original logs. Use null targets on neither rows. Agreement picked a fact on 8/16 such controls per engine per curriculum. Treat expanded role phrases as development data.
* Width, training objective and how far a learning signal travels can all matter. Increased decoy output is compatible with interference or a role-blind shortcut. It cannot identify the cause. Keep original checkpoints. Round 11 isolates the storage question. No role loss, carry clamp or credit window was introduced.

## Next discriminating test

Keep the two original statements, example order and 240 updates fixed per brick. Compare the existing readout loss with a margin against the decoy at the first differing answer byte, on identical prompts and prefixes. Hold core updates fixed. Test same-brick role swaps before adding routing. Score retention, both directions, decoys and no-request cases separately. Freeze unseen worlds and wording before training. Then cross vocabulary and brick location within each wording family. Test temporal credit and carry changes separately. Do not recycle these probes as blind tests after sharing them.
