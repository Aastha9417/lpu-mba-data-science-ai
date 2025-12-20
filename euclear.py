
import math

# ---------------------------
#   INPUT SECTION
# ---------------------------
Z = int(input("Enter Atomic Number (Z): "))
A = int(input("Enter Mass Number (A): "))

# Proton, neutron, and atom mass (user can change for accuracy)
m_p = 1.007276      # proton mass in amu
m_n = 1.008665      # neutron mass in amu
m_atom = float(input("Enter actual atomic mass of element (in amu): "))

# ---------------------------
#   BASIC NUCLEAR VALUES
# ---------------------------
N = A - Z
print("\nNumber of Neutrons (N):", N)

# Constants
R0 = 1.2e-15                     # fm to meter
nucleon_mass_kg = 1.67e-27       # kg
amu_to_kg = 1.66e-27
c = 3e8                           # speed of light

# Mass of nucleus (approx)
m_nucleus = A * nucleon_mass_kg
print("Mass of Nucleus (kg):", m_nucleus)

# ---------------------------
#   NUCLEAR RADIUS
# ---------------------------
R = R0 * (A ** (1/3))
print("Nuclear Radius R (meters):", R)

# Volume
V = (4/3) * math.pi * (R ** 3)
print("Nuclear Volume V (m^3):", V)

# Density
rho = m_nucleus / V
print("Nuclear Density ρ (kg/m^3):", rho)

# ---------------------------
#   MASS DEFECT
# ---------------------------
mass_of_nucleons = Z*m_p + N*m_n
delta_m = mass_of_nucleons - m_atom
print("\nMass Defect Δm (amu):", delta_m)

# ---------------------------
#   BINDING ENERGY (Einstein Formula)
# ---------------------------
BE_MeV = delta_m * 931.5
print("Binding Energy (MeV):", BE_MeV)

BE_per_nucleon = BE_MeV / A
print("Binding Energy per Nucleon (MeV):", BE_per_nucleon)

# ---------------------------
#   RADIOACTIVE DECAY FORMULAS
# ---------------------------
print("\n--- Radioactive Decay Calculator ---")
N0 = float(input("Enter initial number of nuclei (N0): "))
t = float(input("Enter time (t in seconds): "))
T_half = float(input("Enter half-life T1/2 (seconds): "))

# Decay constant
lambda_const = 0.693 / T_half

# N(t)
Nt = N0 * math.e ** (-lambda_const * t)
print("Remaining Nuclei N(t):", Nt)

# Activity A = λN
Activity = lambda_const * Nt
print("Activity A (decays/sec):", Activity)

# Mean life
mean_life = 1 / lambda_const
print("Mean Life τ (seconds):", mean_life)

# ---------------------------
#   EINSTEIN MASS–ENERGY E = mc²
# ---------------------------
mass_for_energy = float(input("\nEnter mass (kg) for E = mc^2: "))
E = mass_for_energy * c * c
print("Energy from E = mc² (Joules):", E)

import math
rho = (3 * m_nucleus) / (4 * math.pi * (R ** 3))
print("Nuclear Density ρ =", rho, "kg/m^3")
