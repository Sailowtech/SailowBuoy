# Electrical wiring (as built)

![Circuit](../report/images/circuit.png)

- **MPPT 1:** panel 1, battery 1, LOAD → weather station + data logger.
- **MPPT 2:** panel 2, battery 2, LOAD → free (planned for the future LED lamp).
- **Battery link:** the two batteries are in parallel through a 2 × 10 mm² H1Z2Z2-K solar
  cable, so both panels charge both batteries. No fuses are installed.
- Station and logger take their power directly from the LOAD output of MPPT 1. Only the
  RS485 data lines A and B are joined on Wago connectors.

## Weather station cable (SenseCAP ONE S500)

![Wiring](../report/images/wiring.png)

| Wire | Function | Connected to |
|---|---|---|
| red | + 12 V | MPPT 1 LOAD + |
| green | GND | MPPT 1 LOAD − |
| white | RS485 A | logger A (Wago) |
| blue | RS485 B | logger B (Wago) |
| 5 grey, 6 pink | heating, needs 24 V | **not connected**, insulated (the buoy runs on 12 V) |
| 4 yellow | not needed for RS485 | insulated |

### How A and B were identified

On an RS485 link at rest, A sits near the logic supply (3.3 V) and B near 0 V. With the
station powered at 12 V, the voltage between each wire and ground was measured:
white 3.15 V → A, blue 0.15 V → B. The logger was opened and its A and B terminals read
directly. Swapping A and B stops the communication.
