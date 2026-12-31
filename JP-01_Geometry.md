# JP-01 — Fixed engineering geometry

| Parameter | Nominal value |
|---|---|
| Column height | 6.0 m |
| Column base / top diameter | 0.8 / 0.5 m |
| Column spacing | 30 m typical |
| T-arm width | 4.0 m |
| Guideway section | 0.5 × 0.5 m |
| Guideway centerline offset | ±1.75 m |
| Guideway centerline separation | 3.5 m |
| Continuous bottom slot | 200 mm (0.200 m) |
| Vehicle length / width / height | 2.6 / 1.55 / 1.60 m |
| Solar collector projected width | 4.0 m |
| Solar arc rise | 0.65 m, provisional reference assumption |
| Traffic circle diameter | 15 m typical; 5 m minimum concept |

## Mandatory relationships
- Two independent continuous traveling lanes, at equal offsets from the column centerline. Both attach beneath the outer 0.5 m of the T-arm. No support crosses either bottom slot.
- T-arms are perpendicular to the local route tangent. Column centered between lanes. Bogies hidden inside guideways; two slender vertical suspension shafts per vehicle.
- Both lanes continue beyond the foreground crop and recede naturally into the distance. Never show a free end in a through route.
- Solar canopy is a uniform transverse arc swept along the route, contiguous on straight and gently curved sections. No canopy over traffic circles.
- Horizontal curvature is permitted; preserve constant transverse offsets. Do not invent a certified curve radius or clearance from these visualization parameters.
- Vehicles on both lanes, opposite directions, irregular spacing. Glass-enclosed stations preferred; grade-level access capability for ADA and cargo.

## References
`References/01_approved_oblique.svg` is the approved perspective reference. `References/EndView.svg` supplies the dimensional end view. Other perspectives are candidates. Where an illustration conflicts with the written structural requirements, flag the conflict rather than silently changing the geometry.

## Vehicle alignment — mandatory
The 2.6 m longitudinal axis is the direction of travel: align the pod and the line joining its two suspension shafts with the local guideway tangent. Both shafts enter the slot of the same independent guideway. A pod rotated 90° across the track is a hard rejection. Typical occupancy is four, with two rows of two facing one another; optional capacity up to six does not imply bus-style seating. The nominal dimensions above remain unchanged by appearance-only feedback.

## 0.1.3 suspension and transverse geometry — mandatory acceptance
Each of the two short slender **vertical** shafts joins the vehicle roof to a bogie entirely hidden inside one guideway. Both enter the 200 mm open underside slot at the center of that same guideway, not its side or outer edge. The shaft and pod longitudinal centerline coincide with the guideway centerline; one shaft near each end of the pod, never one or three. A perspective may obscure the second shaft, but it must exist in the geometry model. No exposed bogies or wheels. Minimize visually exposed shaft length; no unapproved numerical shaft length is specified.

At each T support, both 500 mm independent lanes attach beneath the outer ends of the 4 m crossarm. Their centerlines are at ±1.75 m from the column, never immediately adjacent to the column. Both continue beyond foreground crop; no end cap or obstruction at a T support. The single 4 m wide transverse solar arch is centered over the column and spans BOTH lanes to their outer edges. No second canopy or separate far-lane supports.

Vehicles on either lane have the same nominal physical dimensions. Perspective alone explains apparent size at different depths. Use comparable depth and street people/vehicles to validate apparent size. See `JP-01_Geometry.json` for machine-readable nominal dimensions and relationships.

The pod roof datum remains parallel to the underside of its guideway on straight, level segments. Shorten the visible shaft gap without changing approved nominal vehicle and guideway dimensions.
