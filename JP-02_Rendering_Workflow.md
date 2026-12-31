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

## Functional analogies — experimental prompt addendum
JPods are horizontal elevators traveling along upside-down roads. Like a suspended roller coaster, the bottom centerline of each independent guideway defines the exact line and direction of travel. Two bogies are hidden inside each vehicle's guideway, connected to the upright passenger cabin by two slender vertical shafts through its continuous 200 mm bottom slot. Both shafts and the pod longitudinal centerline lie in the same vertical plane as the slot on a straight section; on curves align the vehicle with its two bogie positions. A long gantry crane is a secondary analogy for suspended payloads, not a reference for trusses or exposed machinery.

Two continuous guideways are symmetrically offset ±1.75 m from the column centerline, attached beneath the outer ends of the 4 m T-arm. Both extend out of the foreground crop. Solar collectors are accessories above the roads, not the roads themselves. Preserve the approved geometry and site alignment. Include diverse passengers and pedestrians, with irregular pod spacing on both lanes.

Verification: trace each bottom slot from foreground to distance. Every pod and both shafts must align with its own lane; no structural obstruction may intersect the travel path. Reject asymmetry, off-axis pods, missing lanes or exposed ends. These analogies supplement, not replace, locked programmatic geometry. Their effectiveness in generative rendering remains experimental.
