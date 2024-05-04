from lib.fractalizer.drawing.image_manager import ImageManager
from lib.simulrunner.simulation.physics.forces import GravitationalForce, ElectromagneticForce, SpringForce, \
    DampingForce
from lib.simulrunner.simulation.physics.physics_body import PhysicsBody
from lib.simulrunner.simulation.simulation import Simulation
from lib.tools.standard import *


class ForceSimulation(Simulation):
    def __init__(self, image_manager: ImageManager, output_path="tmp", bodies=[], forces=[]):
        super().__init__(image_manager, output_path)
        self.bodies = bodies  # List of bodies in the simulation, each is a dict with mass, position, velocity
        self.forces = forces  # List of Force instances

    def apply_forces(self):
        n = len(self.bodies)
        total_forces = np.zeros((n, 3))  # Assuming 3D space

        # Calculate pairwise forces
        for i in range(n):
            for j in range(i + 1, n):
                for force in self.forces:
                    if isinstance(force, (GravitationalForce, ElectromagneticForce, SpringForce)):
                        calculated_force = force.calculate(self.bodies[i], self.bodies[j])
                        total_forces[i] += calculated_force.to_numpy()
                        total_forces[j] -= calculated_force.to_numpy()  # Newton's third law

        # Apply single-body forces like damping
        for i in range(n):
            for force in self.forces:
                if isinstance(force, DampingForce):
                    calculated_force = force.calculate(self.bodies[i])
                    total_forces[i] += calculated_force.to_numpy()

        # Update velocities and positions based on forces
        for i in range(n):
            acceleration = total_forces[i] / self.bodies[i]['mass']
            self.bodies[i]['velocity'] += acceleration  # Update velocity
            self.bodies[i]['position'] += self.bodies[i]['velocity']  # Update position

    def step(self):
        img_copy = self.manager.img.copy()
        self.apply_forces()
        self.i += 1
        return img_copy


# Example usage
if __name__ == "__main__":
    bodies = [
        PhysicsBody(mass=2e30, position=[0, 0, 0], velocity=[0, 0, 0], charge=1e-1),
        PhysicsBody(mass=6e24, position=[1.5e11, 0, 0], velocity=[0, 30000, 0], charge=-1e-1)
    ]
    forces = [
        GravitationalForce(),
        ElectromagneticForce(),
        SpringForce(spring_constant=1e5, rest_length=1e11),
        DampingForce(damping_coefficient=0.1)
    ]

    image_manager = ImageManager(longest_side=10_000, background_color="white")
    force_simulation = ForceSimulation(image_manager=image_manager, bodies=bodies, forces=forces)
    force_simulation.run(steps=1000, save=True)
