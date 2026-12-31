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

## 0.1.2 — Plano feedback loop, 2026-12-31
| Iteration | Outcome | Lesson |
|---|---|---|
| Reproducible Blender 6 m study | Accurate parametric transverse geometry and estimated camera alignment; appearance needed work | Separate model, projection and background; store scripts and parameters |
| User marked road-car occlusion; higher guideways | Cars must obscure supports behind them; requested ~30% higher apparent guideway clearance | Respect depth ordering and relative urban scale |
| Refined vehicle appearance | Good styling; user rejected sideways pod orientation | Longitudinal travel axis and the line joining shafts run parallel to the guideway |
| Long-axis correction | User accepted orientation; requested ~15% shorter apparent pod body | Personal four-seat capsule, two facing rows, not a bus |
| Compact personal vehicle | User called image excellent; requested natural diversity | Include a normal inclusive mix of races, ages and abilities |
| Inclusive appearance pass | Candidate shown for review | Preserve all geometry and appearance corrections; verify independently before treating as a geometry reference |

No claim that the photorealistic rendering is exactly reproduced by the earlier Blender scene; the source scripts describe only the locked 3D study. The 30% and 15% requests were corrections to appearance, not revisions to nominal dimensions. No CAD archive was included in this update.

## 0.1.3 — additional Plano iterations (2026-12-31)
| Review / iteration | Feedback / result | Lesson |
|---|---|---|
| Inclusive compact pods | Riders too large compared with car/street occupants | Scale people by depth and normal seated proportions, not visual emphasis |
| Bidirectional and bike-path views | Both lanes needed; unequal gaps; protected cycling and fewer cars | Show middle-/last-mile partnership; do not equate car-miles and lane-miles |
| Oblique two-way appearance | Canopy failed to span far lane, far pods too small, far guideway too near column | Reject as geometry authority; preserve symmetrical centerline offsets and equal physical pod sizes |
| Centered longitudinal angle | User: overall looks pretty good; connectors too long, odd angle, extra connector on some pods | Exactly two short vertical shafts, same guideway slot/roof centerline, both near each longitudinal end |
| Marked centered view | User: other than details looks pretty good; move attachment into center of underside slot, smaller left riders | Make 200 mm continuous centered slot visible, bogies hidden, check size at comparable depth |
| Latest centered-slot pass | Appearance candidate for review | Structural parameters unchanged; inspect both shafts in a close view; no claim of engineering approval |

The oblique middle/last-mile image documents a design concept, not approved structural geometry. The newest centered view is the preferred appearance candidate for student discussion, with source geometry supplied separately. This integration is a separate review branch; the main branch and experimental calibration remain intact.

## Latest user review (2026-12-31)
Bill judged the centered-slot appearance workable, requesting shorter exposed connectors and a roof datum parallel to the guideway underside. Preserve as an architectural and STEM teaching reference; not a geometry authority. Retain the existing experimental functional-analogy prompt as a separately documented experiment.
