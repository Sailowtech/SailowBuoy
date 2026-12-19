# SailowBuoy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25425357.svg)](https://doi.org/10.5281/zenodo.25425357)

A self-powered surface buoy for the WALTI profiler (Sailowtech / EPFL, autumn semester 2026).
The buoy carries a weather station and its data logger, holds the WALTI, leaves a free space
to lift it for maintenance, and runs on its own solar energy. It was built at the SPOT and
tested on Lake Lucerne on 3 December 2026.

![Buoy on Lake Lucerne](report/images/ft_after.jpg)

## Contents

| Folder | What is in it |
|---|---|
| [`cad/`](cad/) | Fusion designs **mounting_v6** (as tested) and **mounting_vfuture** (next version), as `.f3d` and `.step`, plus the 3D-printed parts |
| [`report/`](report/) | Semester report (LaTeX, Overleaf project): `main.tex`, `references.bib`, `EPFL.cls`, `images/` |
| [`docs/`](docs/) | Technical notes: [components](docs/components.md), [electrical wiring](docs/wiring.md), [energy and stability](docs/energy-and-stability.md) |
| [`scripts/`](scripts/) | Python scripts: mass budget and ballast (`stability.py`), righting torque diagram (`righting_torque.py`) |

## The buoy in short

- **Structure:** PR750-4 foam buoy (1.05 m), four 30×30 aluminium profiles at 70° to a milled top
  plate, aluminium mast (Ø33.7 mm) with Buildify fittings. Everything is bolted.
- **Energy:** two 50 Wp panels on legs 2 and 4, two Victron MPPT 75/15, two 12 V 7 Ah AGM batteries
  in parallel: three days of autonomy without sun.
- **Payload:** SenseCAP ONE S500 weather station at the top of the mast, SenseCAP S2100 data
  logger (LoRaWAN), both on the LOAD output of MPPT 1.
- **Stability:** ballast fixed **rigidly** below the buoy (a rope does not lower the point where
  its weight acts). See [energy and stability](docs/energy-and-stability.md).

## Versions of the CAD (Fusion)

| mounting_v6 (as tested) | mounting_vfuture (next) |
|---|---|
| ![v6](cad/mounting_v6.png) | ![vfuture](cad/mounting_vfuture.png) |

| Version | Description |
|---|---|
| mounting (v5) | Initial design, with the Sealite SL-70 lamp on the mast |
| mounting_v6 | Design changed on site: lamp removed, ballast set empirically (~3 kg on ~1 m profiles under each arm) |
| mounting_vfuture | Next version: rope guide on a cross beam, pulley and winch for the WALTI; small 12 V LED lamp on the LOAD output of MPPT 2 |

## Next steps

- Long field test of the weather station with the full data chain, first without heating.
- Winch and rope guide for the WALTI (vfuture).
- Redo the stability calculation for the final design.
- Speed calibration of the WALTI in the lake (February 2027). The firmware lives in the
  WALTI repository (`15_surf`, SWITCH GitLab), not here.

## Compiling the report

The report is written for Overleaf (pdfLaTeX + BibTeX). Locally: `cd report && latexmk -pdf main.tex`.

## Collaboration

Developed by Sailowtech in collaboration with the **SENSE Lab (EPFL)** and **Eawag**.

- Supervision: Jérôme Chappellaz and Sébastien Lavanchy (EPFL, SENSE Lab)
- Eawag: Damien Bouffard and Christian Dinkel
- Contributions: Tom Romand and Hippolyte Desit (Sailowtech)

## Citing and license

Cite this work with its DOI, [10.5281/zenodo.25425357](https://doi.org/10.5281/zenodo.25425357)
(always points to the latest version), or with the "Cite this repository" button on GitHub (from `CITATION.cff`).
Content licensed under [CC BY 4.0](LICENSE).
