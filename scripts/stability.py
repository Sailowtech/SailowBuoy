"""Mass budget and static stability of the WALTI surface buoy.

Reproduces the numbers of the report (sections "Mass budget and stability"
and appendix "Stability, detailed"). Run: python3 stability.py
"""
import math

RHO = 1000.0          # water density [kg/m3]
h = 0.30              # height of the buoy ring [m]
Rout = 1.05 / 2       # outer radius [m]
Rin = 0.75 / 2        # inner radius [m]
shape = 0.7           # factor for the rounded shape of the ring
immersion = 0.6       # chosen immersion (60 %)

mbuoy = 20.4          # mass of the buoy [kg]
mequip = 23.4         # mass of the equipment (initial design, with lamp) [kg]

# Sum over all items except the ballast of m * (z - (0.15 h + l)),
# with z measured from the ballast. See the report, eq. (ballast).
SUM = 18.7            # [kg m]


def volume():
    return shape * math.pi * h * (Rout**2 - Rin**2)


def missing_mass():
    """Mass still available at 60 % immersion (ballast + WALTI holder)."""
    return immersion * volume() * RHO - mbuoy - mequip


def required_ballast(l):
    """Minimum ballast [kg] fixed RIGIDLY at a distance l [m] below the buoy.

    Only valid for a rigid link: on a flexible rope the weight of the
    ballast acts at the attachment point, whatever the rope length.
    """
    return SUM / (0.15 * h + l)


if __name__ == "__main__":
    print(f"buoy volume      : {volume():.3f} m3")
    print(f"available mass   : {missing_mass():.1f} kg")
    for l in (1.0, 2.0, 3.0):
        m = required_ballast(l)
        ok = "fits" if m <= missing_mass() else "too heavy"
        print(f"l = {l:.0f} m -> ballast > {m:.1f} kg ({ok})")
