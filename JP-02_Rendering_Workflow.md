# JP-02 — Production workflow and master prompt

## Workflow
1. Obtain or generate a recognizable city background without JPods. Label synthetic scenes as conceptual, not surveyed site photographs.
2. Define route centerline on the intended right-of-way (median, street, etc.). Establish camera, horizon, ground plane and scale using known dimensions where available; otherwise log estimates.
3. Construct geometry from JP-01 using a single route centerline and local transverse offsets. For the approved camera, reuse the original SVG coordinates. For new cameras, project the same 3D dimensions; do not stretch a 2D reference to fit.
4. Add pods on both lanes with correctly aligned shafts and occlusion. Preserve all infrastructure geometry.
5. Render materials, lighting, shadows and reflections on separate layers. Composite programmatically; never send the locked infrastructure through a generative redraw.
6. Verify, record assumptions and obtain approval. Export editable SVG and PNG plus independent layers. Save source scripts and camera/route parameters when available.

## Copyable master prompt
Create a photorealistic JPods architectural visualization of [LOCATION], from [VIEW]. Use JP-01 and the selected SVG/PNG reference as authoritative. Generate only the city background with AI; construct and composite infrastructure programmatically. Follow [ROUTE CENTERLINE]. Calibrate the camera and scale against known objects. Keep two continuous parallel guideways at ±1.75 m from centered 6 m columns, beneath both ends of the 4 m T-arms. Preserve 500 mm square guideways, 200 mm bottom slots, uniform transverse solar arc, and pods on both lanes. Both guideways must extend beyond the foreground crop. Gentle horizontal curves are allowed without changing transverse geometry. Preserve approved elements during revisions. Report failures and assumptions; do not label an unverified result approved.

## Acceptance checklist
- [ ] Two distinct continuous guideways; no exposed foreground ends.
- [ ] Centered columns, symmetric T-arms above both lanes, unobstructed slots.
- [ ] Uniform solar arc and constant transverse offsets through curves.
- [ ] Column bases follow the intended route.
- [ ] Camera and scale checked; 6 m height and 0.8/0.5 m diameters consistent.
- [ ] Correct vehicle dimensions, two shafts, both lanes populated, irregular spacing.
- [ ] Materials, shadows and occlusion credible; location represented accurately or labeled conceptual.
- [ ] Editable master, preview, parameters and log saved; approval scope recorded.

## Task-specific prompt addendum (0.1.1)
Create an attractive, vibrant, walkable community in which JPods is a subtle enabling feature. Prioritize architectural appeal, recognizable surroundings and credible relative scale over manufacturing detail. Use JP-04 for styling and select only relevant references. Use original CAD as a source for simplified exterior assets, not as a requirement to render internal mechanisms. For a city view, use the approved geometry, vehicle appearance reference and relevant site background. For educational graphics, use JP-05 and JP-06 instead of loading unrelated CAD.

Review aesthetic quality separately from geometry and site alignment. Do not label a conceptual rendering as engineering certification.

## 0.1.2 visual refinement and acceptance checklist
- [ ] Correct depth ordering: a nearer road vehicle must occlude the part of a median column behind it, not vice versa. Use foreground masks or 3D depth.
- [ ] Calibrate apparent clearance against familiar cars, pedestrians and buildings. The Plano review requested about 30% more apparent guideway height relative to the first 6 m render. Adjust the camera/site presentation rather than silently changing the nominal 6 m column or engineering dimensions.
- [ ] Each pod’s 2.6 m long axis and pair of slender suspension shafts follow the same guideway tangent; never transverse.
- [ ] Pods are aesthetically compact personal vehicles, not elongated shuttles. Plano review requested about 15% shortening of the earlier appearance; retain physical dimensions in the 3D master.
- [ ] Two facing rows, typically four travelers (one travel party), no strangers forced to share. Vary occupancy and spacing naturally.
- [ ] Authentic inclusive mix of races, skin tones, ages and abilities, among pedestrians and pod riders. Avoid stereotyped portrayals or a homogeneous crowd.
- [ ] For photorealistic appearance passes, compare against the approved geometry and source image; do not substitute a generated image for a validated 3D/SVG geometry master. Save the candidate separately.

Appearance principle: **personal mobility, not small-scale mass transit**. Show just-in-time flow and distributed capacity using compact individual pods instead of increasing seats per vehicle.

## 0.1.3 hard acceptance checks (review each edit)
- [ ] Camera projection: both guideway centerlines at equal 1.75 m transverse offsets from the common column; no far lane tucked against its column. Both deck beams remain continuous out of frame, no capped end at the T-arm.
- [ ] Single arched solar collector across both guideways. No missing far-half collector or additional independent canopy.
- [ ] Each pod is the same physical size on both lanes (2.6 × 1.55 × 1.60 m); compare projected pods at similar depth. Do not make far-lane pods miniature to force a sense of distance.
- [ ] Exactly two short slender vertical shafts per pod; both upper ends at the center of the same guideway bottom slot, not edge or side. Both lower ends on the pod roof longitudinal centerline; shafts aligned front-to-back; hidden bogies. No extra connectors. Check a close, under-canopy view where possible.
- [ ] Normal head/body scale across seated travellers, cars and street pedestrians, accounting for depth. Do not enlarge passengers to make faces more visible.
- [ ] Bidirectional pods on both lanes with varied gaps and occupancy; not a uniformly spaced procession.
- [ ] Protected bike path, accessible walking, proximity to destinations and fewer cars, where the city brief requests reallocation of motor-lane or parking space. Do not claim actual lane-mile savings from an image alone.

For a failed visual test, record the defect and reject the image as a geometry reference. The machine-readable geometry and approved end view are the source of truth; a pretty rendering never supersedes them.

## Functional analogies — experimental prompt addendum
JPods are horizontal elevators traveling along upside-down roads. Like a suspended roller coaster, the bottom centerline of each independent guideway defines the exact line and direction of travel. Two bogies are hidden inside each vehicle's guideway, connected to the upright passenger cabin by two slender vertical shafts through its continuous 200 mm bottom slot. Both shafts and the pod longitudinal centerline lie in the same vertical plane as the slot on a straight section; on curves align the vehicle with its two bogie positions. A long gantry crane is a secondary analogy for suspended payloads, not a reference for trusses or exposed machinery.

Two continuous guideways are symmetrically offset ±1.75 m from the column centerline, attached beneath the outer ends of the 4 m T-arm. Both extend out of the foreground crop. Solar collectors are accessories above the roads, not the roads themselves. Preserve the approved geometry and site alignment. Include diverse passengers and pedestrians, with irregular pod spacing on both lanes.

Verification: trace each bottom slot from foreground to distance. Every pod and both shafts must align with its own lane; no structural obstruction may intersect the travel path. Reject asymmetry, off-axis pods, missing lanes or exposed ends. These analogies supplement, not replace, locked programmatic geometry. Their effectiveness in generative rendering remains experimental.

## Latest visual review
Keep exposed shafts as short as practical, with the roof datum parallel to the guideway underside on straight, level segments. No numeric length is approved. The centered Plano rendering is workable for appearance, not a dimensional reference. Trace each slot before accepting each image; a second shaft hidden by perspective is not evidence of a missing shaft.
