from lib.simulrunner.simulation.physics.momentum import Momentum
from lib.simulrunner.simulation.physics.position import Derek


class PhysicsBody:
    def __init__(self, mass, position, velocity, charge=0):
        self.mass = mass
        self.position = Derek(position)
        self.momentum = Momentum(mass, velocity)
        self.charge = charge

    def __repr__(self):
        return f"PhysicsBody(mass={self.mass}, position={self.position}, momentum={self.momentum}, charge={self.charge})"

    def __getitem__(self, key):
        """
        Allows dictionary-like access to attributes.
        """
        if key in self.__dict__:
            return getattr(self, key)
        elif hasattr(self.__class__, key):
            return getattr(self, key)
        else:
            raise KeyError(f"{key} is not a valid attribute of PhysicsBody.")

    @property
    def velocity(self):
        return self.momentum.velocity

    @velocity.setter
    def velocity(self, new_velocity):
        """
        Setter for the velocity property.
        """
        self.momentum.velocity = new_velocity

    def update_position(self, dt):
        # Update position based on current velocity
        self.position += self.velocity * dt
