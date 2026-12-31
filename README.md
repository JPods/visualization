# JPods Architectural Visualization Standard (JP-AV-01)

Version 0.1.3 — integration candidate, 2026-12-31.

Purpose: geographically recognizable visualizations with repeatable engineering geometry. Change the environment, not the engineering geometry. Engineering geometry is fixed; route geometry adapts to the city.

- [Geometry standard](JP-01_Geometry.md)
- [Production workflow and reusable prompt](JP-02_Rendering_Workflow.md)
- [Rendering log](JP-03_Rendering_Log.md)
- [Plano case study](Cities/TX_Plano/README.md)
- [STEM: Imagine Your Walkable City](STEM/README.md) — student starter kit
- [Machine-readable nominal geometry](JP-01_Geometry.json)

The approved oblique reference is the baseline for structural appearance. Other perspectives are candidate references. Plano now has source files for a reproducible 6 m geometry study and a photorealistic refinement. The visual feedback has been captured; the latest inclusive appearance remains a candidate, not an engineering master. This is a visualization standard, not structural certification.

## Versioning
Commit work incrementally. Keep approved reference files unchanged unless a documented revision is approved. Use branches for experiments, record failed attempts in the log, and merge validated improvements. Tag each reviewed version; reserve 1.0.0 for a repeatable validated production workflow. Record file paths, parameters, camera assumptions and approval scope in every experiment.

## Added in 0.1.1
- [Architectural style](JP-04_Architectural_Style.md): aesthetics are the primary objective within credible structural constraints.
- [Educational graphics](JP-05_Educational_Graphics.md) and [data assumptions](JP-06_Data_and_Assumptions.md).
- [CAD asset register](CAD/README.md), vehicle appearance and urban scale references.
- [Historical visual standard](References/Historical/JPods-Visual-Standard.md).

## Added in 0.1.2
- Plano reproducible 3D calibration study and refined appearance candidate.
- Mandatory longitudinal pod orientation, four-seat privacy, correct foreground occlusion and inclusive people.
- Visual-proportion guidance separated from nominal engineering dimensions.

The visual calibration uses an estimated camera on a synthetic background. No STEP conversion or surveyed clearance is claimed. The next milestone remains a repeatable v0.2.0 workflow that reconciles the polished appearance with the parametric geometry.

## Added in 0.1.3
- Human-scale passengers, opposite directions and uneven spacing, identical pod sizes, short in-line shaft pairs centered in slots, continuous canopy and symmetric rails.
- The centered Plano view was judged workable for architectural presentation; the short shaft gap, parallel roof datum, and varied spacing remain refinement targets. Compare with dimensional references for structural use.
- Student-ready prompt, reference images, peer checklist and lane-mile maintenance worksheet.

The original CAD/geometry masters remain unchanged. No conceptual image is dimensional engineering authority.

This review branch preserves the existing experimental v0.2.0 prompt analogies and calibration note. Full-resolution PNGs and generated Blender/SVG files remain in the previously delivered v0.1.3 archive; the branch contains the selected architectural WebP preview, sample geometry scripts and student materials. No experimental image is designated as a geometry master.
