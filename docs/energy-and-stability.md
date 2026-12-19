# Energy and stability

## Energy budget

```
E day      = 40 Wh                     (measured by Eawag)
E night    = 40 · 16/24 ≈ 27 Wh        (16-hour winter night)
E stored   = 27 / 0.5 = 54 Wh          (AGM, 50 % depth of discharge)
C          = 54 / 12 = 4.5 Ah
C 3 days   = 3 · 4.5 = 13.5 Ah         (three days without sun)
installed  = 2 · 7 = 14 Ah ≥ 13.5 Ah   (2 × PC7-12 in parallel)
```

Lab measurement of the station: 0.031 A at 12 V = 0.37 W ≈ 9 Wh/day. The Eawag value
(40 Wh/day) is kept for the sizing, as a margin. Panels at 70° receive ~17 % more energy
in December than at 35° (PVGIS).

## Static stability

The buoy stays upright if its centre of gravity G is below its centre of buoyancy B
(conservative rule). With heights z measured from the ballast, fixed at a distance l below
the buoy (h = 0.3 m) and a margin:

```
Σ mᵢ zᵢ / Σ mᵢ  <  0.15·h + l      →      m ballast  >  18.7 / (0.15·h + l)
```

| l | required ballast | fits the ~9.4 kg available? |
|---|---|---|
| 1 m | 17.9 kg | no |
| 2 m | 9.1 kg | yes |
| 3 m | 6.1 kg | yes |

Run `python3 scripts/stability.py` to reproduce these numbers.

### The ballast must be fixed rigidly

On a flexible rope, the ballast hangs vertically below its attachment point whatever the
tilt of the buoy: its weight acts at the attachment point, and a longer rope does not help.
On a rigid link (profile or rod, bolted without any joint) the ballast tilts with the buoy and
its weight acts low, which creates the righting torque `M = m·g·(zB − zG)·sin θ`.
`scripts/righting_torque.py` draws the three cases (upright, rigid link, rope).

### Limits

- The calculation was made for the initial design, with the lamp and the iron Buildify elbow
  fittings. For v6 (lamp removed) the ballast was set empirically on the lake.
- The analysis is static: waves, gusts and the inertia of the buoy are not included.
