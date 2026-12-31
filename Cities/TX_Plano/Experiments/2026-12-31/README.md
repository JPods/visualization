# Plano Legacy West — six-meter calibration experiment

Status: **candidate for Bill's review**, not an approved production or engineering model. Base: the v0.1.1 reference package. Background is the same synthetic city scene; not a surveyed photograph.

## What changed

The approved median alignment is preserved by calibrating the 3D route to the prior reference at the first four column bases (approximately 1256,735; 510,626; 352,604; 284,594 pixels). The calculated centers are 1256,735; 507,626; 353,603; 287,593. A 1.7 m camera height and a 569 pixel horizon are visual estimates, not site measurements. Columns are modeled at 6.0 m (0.8 m base, 0.5 m top; nominal 30 m spacing), rather than stretched in 2D. The 4 m T-arm is over both independent 500 mm square guideways, at ±1.75 m offsets, with a 200 mm continuous opening at each bottom. The solar shell remains a simple transverse circular arc swept along the route, with 0.65 m rise as a provisional aesthetic assumption. Pods are modeled separately with two suspension shafts, in irregular spacing on both lanes.

## Files

- `Plano_6m_composite.png`: presentation preview, conceptual.
- `Plano_6m_composite.svg`: independently editable raster layers (background + locked 3D rendering); use the Blender scene to edit actual geometry.
- `Plano_background.jpg`: unchanged v0.1.1 background.
- `Plano_infrastructure.png`: transparent foreground with shadows.
- `Plano_6m.blend`: editable 3D scene.
- `render_plano.py`: procedural model and render script; run in Blender.
- `Plano_camera.json`: visual calibration and fixed dimensions.
- `compose.py`: composite PNG and layered SVG using Pillow.

Vehicle bodies are styled simplified exterior proxies, not a converted STEP model; the scene is illustrative. Camera alignment, glazing, road clearances, material appearance and exact dimensions in a real deployment require independent verification. This source study is distinct from the branch's v0.2.0-candidate.md and the photorealistic architectural reference. The rendered PNG/SVG and .blend are generated outputs, available in the v0.1.3 archive rather than committed in this review branch.

## Reproduce

`blender -b --python render_plano.py` then `python compose.py`.
