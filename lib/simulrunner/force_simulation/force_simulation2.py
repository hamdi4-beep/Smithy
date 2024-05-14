from lib.fractalizer.drawing.image_manager import ImageManager
from lib.simulrunner.simulation.physics.forces import GravitationalForce, ElectromagneticForce, SpringForce, \
    DampingForce, HigherStrongerFasterForce
from lib.simulrunner.simulation.physics.physics_body import PhysicsBodyFactory
from lib.simulrunner.simulation.physics.position import Derek
from lib.simulrunner.simulation.simulation import Simulation
from lib.tools.standard import *


class ColorfulForceSimulation(Simulation):
    def __init__(self, image_manager: ImageManager, output_path='now', bodies=None, forces=None):
        super().__init__(image_manager, output_path)
        if forces is None:
            forces = []
        if bodies is None:
            bodies = []
        self.bodies = bodies
        self.forces = forces

    def apply_forces(self):
        n = len(self.bodies)
        total_forces = np.zeros((n, 5))

        # Calculate pairwise forces
        for i in range(n):
            for j in range(i + 1, n):
                for force in self.forces:
                    if isinstance(force, (ElectromagneticForce, SpringForce, HigherStrongerFasterForce)):
                        calculated_force = force.calculate(self.bodies[i], self.bodies[j])
                        total_forces[i] += calculated_force.to_numpy()  # Only update velocity dimensions
                        total_forces[j] -= calculated_force.to_numpy()  # Newton's third law

        # Apply single-body forces like damping
        for i in range(n):
            for force in self.forces:
                if isinstance(force, DampingForce):
                    calculated_force = force.calculate(self.bodies[i])
                    total_forces[i] += calculated_force.to_numpy()  # Only update velocity dimensions

        # Update velocities
        for i in range(n):
            acceleration = total_forces[i] / self.bodies[i].mass
            self.bodies[i].velocity += acceleration  # Update velocity

        # Update colors
        for i in range(n):
            acceleration = total_forces[i] / self.bodies[i].mass
            self.bodies[i].position.accelerate_rgb(acceleration)  # Update color dimensions

    def draw_frame(self):
        img_width, img_height = self.manager.img.width, self.manager.img.height
        for body in self.bodies:
            x = np.int64(body.position[0] % img_width)
            y = np.int64(body.position[1] % img_height)
            r, g, b = tuple(map(np.int64, body.position.rgb))
            body.postion = Derek(x, y, r, g, b)
            # Calculate circle coordinates
            x0, y0 = x - body.radius, y - body.radius
            x1, y1 = x + body.radius, y + body.radius
            # Draw the circle
            self.draw.ellipse((x0, y0, x1, y1), fill=(r, g, b))

    def step(self):
        img_copy = self.manager.img.copy()
        self.apply_forces()
        self.draw_frame()
        self.i += 1
        return img_copy


# Example usage
if __name__ == "__main__":
    # Define the number of simulations
    N_simulations = 25

    for sim_num in range(N_simulations):
        # Define chaos_helper ranges for each parameter
        mass_range = (chaos_helper.uniform(0.0, 100000.0), chaos_helper.uniform(0.0, 100000.0))
        position_range = (chaos_helper.uniform(-10000.0, 10000.0), chaos_helper.uniform(-10000.0, 10000.0))
        velocity_range = (chaos_helper.uniform(-10000.0, 10000.0), chaos_helper.uniform(-10000.0, 10000.0))
        charge_range = (chaos_helper.uniform(-10000.0, 10000.0), chaos_helper.uniform(-10000.0, 10000.0))

        # Create the PhysicsBodyFactory with chaos_helperized parameters
        physics_body_factor = PhysicsBodyFactory(radius=25,
                                                 mass_range=mass_range,
                                                 position_range=position_range,
                                                 velocity_range=velocity_range,
                                                 charge_range=charge_range)

        # Define number of bodies and create bodies
        num_bodies = chaos_helper.randint(2, 1000)
        bodies = []
        for i in range(num_bodies):
            body = next(physics_body_factor)
            bodies.append(body)

        # Define forces
        forces = [
            GravitationalForce(),
            ElectromagneticForce(),
            SpringForce(spring_constant=1e5, rest_length=1e11),
            DampingForce(damping_coefficient=0.1)
        ]

        # Create an ImageManager instance
        image_manager = ImageManager(longest_side=10_000, background_color="black")

        # Create a ColorfulForceSimulation instance
        simulation = ColorfulForceSimulation(image_manager=image_manager, bodies=bodies, forces=forces)

        # Run the kankei_force_simulation
        simulation.run(steps=1000, save=True)
