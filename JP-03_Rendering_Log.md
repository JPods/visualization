# JP-03 — Rendering log

Retrospective summary through 2026-12-31. Sequence reflects conversation order, not exact timestamps.

| Experiment | Result | Lesson / next action |
|---|---|---|
| Text prompts and photorealistic edits | Repeated asymmetric supports, blocked slots, truncated lanes | Reject defective geometry; do not reuse as structural reference |
| Programmatic oblique SVG | User approved | Preserve as master reference |
| Five-perspective library | Additional views produced | Review individually; add curved views later |
| SVG-guided photorealistic generation | Continued geometry drift | Reference prompting alone insufficient |
| Locked SVG composite, Plano | Structure accepted; median alignment rejected | Separate engineering geometry from route alignment |
| Median-aligned projection, Plano | Alignment accepted; columns appear shorter than 6 m | Keep base locations; recalibrate camera/vertical scale without distorting cross-section |

## Next experiment
Correct Plano column scale, preserving approved median alignment. Then refine vehicles and lighting. No final photorealistic approval yet.

## Entry template
- Date / experiment ID / Git commit:
- Location / source background / reference revision:
- Route and camera parameters / scale evidence:
- Changes / unchanged elements:
- Output paths / script version:
- Checklist results / defects / assumptions:
- Approval (geometry, alignment, scale, realism separately):
- Next action:

## 0.1.1 reference update — 2026-12-31
- User clarified that aesthetics are more important than engineering detail for architectural images; retain credible geometry and scale.
- Added historical visual standard (December 4), including compact offline stations, open traffic circles, walkable mesh and educational graphics.
- Added urban clearance illustration as scale-only reference; its 2.2 m assembly and 2.5 × 1.4 × 1.8 m pods differ from JP-01. Do not use it to replace master dimensions.
- Added vehicle appearance reference and two original STEP files to the asset register. Conversion and visual inspection of CAD remain pending.
- No changes to approved SVG geometry or Plano alignment. Six-meter visual scale remains unresolved.
