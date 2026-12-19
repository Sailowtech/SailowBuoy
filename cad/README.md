# CAD (Fusion 360)

Exported from the Fusion project *Walti*, folder *Design de l'assemblage complet*, on 19 December 2026.

| Design | Files | Description |
|---|---|---|
| **mounting_v6** (Fusion v4) | [`.f3d`](mounting_v6.f3d) · [`.step`](mounting_v6.step) | Design as tested on Lake Lucerne (3 Dec 2026): lamp removed from the mast, station alone on the axis. Ballast set empirically (~3 kg on ~1 m profiles under each arm). |
| **mounting_vfuture** (Fusion v6) | [`.f3d`](mounting_vfuture.f3d) · [`.step`](mounting_vfuture.step) | Next version: cross beam with a rope guide, pulley and winch for the WALTI; small 12 V LED lamp on the top plate, powered by the LOAD output of MPPT 2. |

`.f3d` keeps the full Fusion history and components (open with Fusion: *File → Open → Open from my computer*).
`.step` opens in any CAD software (geometry only).

| mounting_v6 | mounting_vfuture |
|---|---|
| ![v6](mounting_v6.png) | ![vfuture](mounting_vfuture.png) |

## 3D-printed parts (`parts/`, PETG)

| File | Part |
|---|---|
| `Cale_lampe_PETG.step` | M8 adapter (shim) for the lamp, 50 × 22 mm, Ø8.4 through hole |
| `Support_datalogger_PETG.step` | Support of the SenseCAP S2100 data logger |
| `cale_batterie_v1.step` | Battery shim in the waterproof box |
