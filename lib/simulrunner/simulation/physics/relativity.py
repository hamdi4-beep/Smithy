import numpy as np


def relativistic_momentum(mass, velocity=None, energy=None, c=299792458):
    """
    Calculate the relativistic momentum for massive and massless particles.

    Parameters:
    mass : float or np.array
        Mass of the object (in kilograms). Set to 0 for photons.
    velocity : float or np.array, optional
        Velocity of the object (in meters per second). Not used for photons.
    energy : float or np.array, optional
        Energy of the particle (in joules), used for massless particles like photons.
    c : float, optional
        Speed of light in vacuum (in meters per second).

    Returns:
    float or np.array
        Relativistic momentum of the particle in kg*m/s.
    """
    if mass == 0 and energy is not None:
        # For massless particles like photons
        return energy / c
    elif mass != 0 and velocity is not None:
        # For massive particles
        gamma = 1 / np.sqrt(1 - (velocity / c) ** 2)
        return mass * velocity * gamma
    else:
        raise ValueError("Insufficient parameters to calculate momentum.")


if __name__ == '__main__':
    # Example usage:
    # For a massive particle
    mass = 1.0  # kg
    velocity = 2.5e8  # m/s
    momentum_massive = relativistic_momentum(mass, velocity=velocity)
    print(f"Relativistic Momentum of massive particle: {momentum_massive} kg*m/s")

    # For a photon
    energy = 1.5e-13  # joules
    momentum_photon = relativistic_momentum(0, energy=energy)
    print(f"Relativistic Momentum of photon: {momentum_photon} kg*m/s")
