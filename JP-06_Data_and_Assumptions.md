# JP-06 — Data and assumptions

Source: `References/Historical/JPods-Visual-Standard.md`, reconstructed December 4, 2026 exchange. These are historical scenario values, not independently validated benchmarks.

| Mode | People/hour/lane | Land per moving person (m²) |
|---|---:|---:|
| Bus | 360 | 116 |
| Car | 2459 | 63 |
| Metro | 3149 | 91 |
| Motorcycle | 3198 | 30 |
| Bicycle | 3727 | 8.9 |
| Walking | 6336 | 2.2 |
| JPods | 8415 | 0.9 |

Throughput = 3600 / headway (seconds) × average passengers per dispatched vehicle. At 0.5 s and 1.17 passengers the example yields 8424/hour, not exactly the historical 8415. Actual throughput depends on merges, stations, separation and empty repositioning.

PER = start-stop cycles × (vehicle mass + payload mass) / payload mass. A 250 kg vehicle with 90 kg payload and one cycle gives 3.78. PER is an inertial burden indicator, not a complete energy or cost model. Historical PER and cost figures are retained in the source document; costs are not independently verified or normalized.

A 1 × 2 mile perimeter is 6 route miles, enclosing 1280 acres. At 30 m spacing approximately 322 supports, with assumed 1 m² footprint each, occupy about 0.0062% of enclosed land, excluding stations and other infrastructure.

Solar arc rise 0.65 m is provisional. Plano camera scale remains estimated. Do not use the clearance illustration as a certified clearance calculation.
