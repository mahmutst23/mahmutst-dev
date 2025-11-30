# Neutron final energy after elastic scattering
# Python 3+

import math

def neutron_final_energy(A, theta_deg, E0_MeV=1.0):
    theta = math.radians(theta_deg)
    alpha = ((A - 1)/(A + 1))**2
    E_ratio = 0.5 * ((1 + alpha) + (1 - alpha) * math.cos(theta))
    return E_ratio * E0_MeV

if __name__ == "__main__":
    A = float(input("Enter mass number A: "))
    theta = float(input("Enter scattering angle theta (deg): "))
    Ef = neutron_final_energy(A, theta)
    print("Final neutron energy (MeV):", Ef)
