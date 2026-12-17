# 1. Design contract | What Jonathan wants preserved

## Four tiers and the authority boundary

Jonathan distinguishes a durable memory from a rule Lucy cannot change. The most permanent fact may have an external correction procedure. A firmware mechanism is part of what defines this version of Lucy. He compared this to the way a baby does not learn to make its heart, kidneys or liver work. The biological examples motivate a software distinction. They are not anatomical claims or validation of the design.

| Tier | Behavior in the controlled Bank experiment | What that proves |
|---|---|---|
| T0 | First teach, later overwrite and delete allowed | Ordinary mutable slot |
| T1 | Overwrite and delete allowed, age-dependent gain falls from 10/10 to 9/10 and then 8/10 at 15 and 30 ticks | A particular decay policy |
| T2 | Later overwrite blocked, explicit deletion allowed | Protected against routine replacement |
| T3 | First teach into unused slot allowed, subsequent overwrite and delete blocked | A simulated highest protection level inside one event API |

See early/Lucy-Tiers-CPU/tiers.py, especially Bank.event, save and load. A caller with direct write access to the arrays, checkpoint, code or tier assignment can escape those masks. T3 as currently simulated admits an initial write. The proposed firmware boundary needs to define who performs provisioning and how it closes. The R21 Python process is not a protected firmware environment.

**Owner requirement.** Growth and brick copying can run automatically. Lucy cannot rewrite the underlying firmware through learning, sleep, self-editing or tools she controls. An externally authorized change can result in a separately versioned clone. No version should silently replace the original. A program that acts on Lucy's own arbitrary instructions to rewrite those rules would defeat the boundary.

**Engineering proposal for review.** Put the minimal growth, allocation, identity checks, permission checks and recovery rules into an externally versioned component. Keep learned thresholds and learned contents writable only where the contract explicitly allows it. Separate provisioning from operation. Bind each checkpoint to its firmware version, state schema, model identity and parent snapshot. Have an independent loader verify the binding before accepting a restore. Keep a recoverable previous version. A writable checksum file beside writable weights is a corruption check, insufficient as access control. Jonathan has not approved a final list of immutable routines. In particular, freezing an English phrase list would lock in current errors. Prefer to protect the requirement for safe change while testing alternative language mechanisms as data.

## The four kinds of growth we must keep separate

1. **Numerical carry.** A discrete weight can retain subthreshold update pressure. Spend only what a real digit movement consumes. At saturation, excess may persist and later oppose reversal. Measure cancellation time and correction cost. A zero visible digit change can still leave a measurable state difference.
2. **Scalar spill.** Moving excess pressure into a different coordinate changes the computation. The early direct attempt failed. That failure remains in the record. It does not settle the question of adding a new record or child head.
3. **Content spillover.** A full brick can pass a new fact to a child before any error occurs. Related information can be near a parent while occupying distinct space. If five or six records fit and twenty arrive, four bricks in total suffice under ideal packing, one root and three additional bricks. The actual need may be higher when groups are incompatible. A child should not require erasing its parent.
4. **Activity-driven specialization.** Frequently useful routes can gain additional access paths, rehearsal or processing allocations. Jonathan used the pianist, blind person and architect as intuitions about specialization through use. The experiment only approximates this with additional confirmed phrases. It did not demonstrate biological learning or an automatic change of sensory cortex.

## Keep every verified foothold

Jonathan's wording was “If you make progress, you keep it.” His sequence “f fo for forw forwa forwar forward!” deliberately illustrates partial progress. A failed attempt can improve a verified component before an entire answer works. His lightning analogy describes weak routes exploring alternatives, converging, leaving traces and sometimes making a later attempt easier. The later clarification governs credit. A residual trace by itself is not evidence of improvement. A worsening guess does not earn durable credit just because it occurred.

The foal first gets farther off the ground, then stands, then walks. The climber keeps three secure contacts while trying the fourth. The relevant software behavior is to preserve the previous working state, stage a candidate separately, check it on both its new task and the functions that depended on the old route, then decide whether the old route is safe to release. A failed candidate does not cancel credit earned elsewhere. The eye example is the test of locality. Poor hearing does not count against a visual specialist. On the same task a challenger may fail to advance, receive zero added credit and be rejected while the champion remains accessible. No global trust decay follows from unrelated failure.

Record the smallest independently verifiable gain, its input, responsible block, task, supporting evidence, previous score, replacement score and checkpoint. A lower training loss can be evidence for investigation. It does not automatically authorize a permanent write. Keep answer correctness, role correctness, abstention, byte-prefix progress and route selection distinct. When the evaluation set becomes a guard, retire it as blind evidence.

## Addressing, intersections and permanence

Jonathan's target is an unlabeled placement rule where content determines an address. Exact repetition should refresh the same record without deleting it. Similar but distinct content can sit nearby and acquire links. A naturally bounded local index may have several outgoing edges and multiple parents or cross-links. A frequently traversed destination, or one supported by multiple independent paths, may justify a new index. His example of roughly a dozen associations was illustrative. There is no mandated fan-out, fixed human capacity or medical inference. His weather example traversed national, Pennsylvania, Luzerne County and Wilkes-Barre pages, then linked to warnings, utilities, supplies and possibly back to earlier pages. The desired structure can be a graph with cycles. A strict tree is only one implementation stage.

Identity and neighborhood answer separate questions. Complete canonical content supplies an equality check. A finite digest accelerates lookup. Collision handling preserves unequal contents. A semantic vector is a fallible neighborhood cue. An exact byte representation can distinguish equivalent meanings written differently. Store provenance and version links when text changes. A contradictory revision should survive as a distinct candidate pending adjudication. The round did not decide which version should be current. Do not replace a source merely because it resembles another.

Rarity weighting, intersection and independent confirmation are separate. A selective vote can handle an informative clue even when a bad clue is present. An intersection can find a unique crossing when no clue suffices by itself. In the synthetic R8 grid the hybrid used normal routing first and a conditional intersection fallback. This demonstrates a useful policy on that benchmark. It does not prove that weighted voting can never represent conjunction. A lower threshold can change the grid result and also change false positives. More importantly, a uniquely matching wrong intersection is possible. Count independent sources, not repeated descendants, mirrored prompts or two judges repeating a shared mistake. Preserve a retrieval budget, cycle detection and the precise evidence for each promotion.

## Who taught what

A built-in mechanism for making a child is legitimate under this design. A rule that directly supplies the answer to a benchmark has different evidentiary value. Record every supplied cue, target, mapping, judge result and protected set. An activity event can legitimately say which document a user selected. That supports association learning from a successful retrieval. To claim autonomous discovery, remove the answer link and independently score the inferred association. R21's confirmed result and its unconfirmed control differ sharply. That distinction belongs in every summary.
