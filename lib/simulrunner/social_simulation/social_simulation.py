from lib.aery.friendsters.friendster_factory import FriendsterFactory
from lib.simulrunner.simulation.physics.forces import GravitationalForce, ElectromagneticForce, StrongNuclearForce, \
    HigherStrongerFasterForce, SpringForce, DampingForce
from lib.tools.graphs.kankei import Kankei
from lib.tools.standard import *


class KankeiForceSimulation:
    def __init__(self, kankei_instance, output_path="now"):
        self.kankei = kankei_instance
        # Ensure the output path exists and is set up correctly.
        self.output_path = make_path_exist(relative_project_temp_path(), 'kankei_force_simulation', output_path)
        self.i = 0  # Frame counter
        # Initialize different forces
        self.forces = [
            GravitationalForce(),
            ElectromagneticForce(),
            StrongNuclearForce(strength_constant=1e-2),
            HigherStrongerFasterForce(strength_constant=1e-3, psi=chaos_helper.wave_function),
            SpringForce(spring_constant=1e4, rest_length=5),
            DampingForce(damping_coefficient=0.1)
        ]
        self.c_squared = (299792458 ** 2)  # Speed of light squared

    def apply_forces(self):
        """
        Calculate and apply forces to each particle in the network using multiple force types.
        This method now uses a structure that respects Newton's third law more directly
        and manages single-body forces more efficiently.
        """
        nodes = list(self.kankei.network.nodes(data=True))
        n = len(nodes)
        total_forces = np.zeros((n, 3))  # Assume 3D forces

        # Calculate pairwise forces
        for i in range(n):
            for j in range(i + 1, n):
                particle1 = nodes[i][1]['particle']
                particle2 = nodes[j][1]['particle']
                for force in self.forces:
                    if isinstance(force, (
                            GravitationalForce, ElectromagneticForce, SpringForce, HigherStrongerFasterForce,
                            StrongNuclearForce)):
                        try:
                            calculated_force = force.calculate(particle1, particle2)[:3]
                            calculated_force = np.clip(calculated_force, -self.c_squared, self.c_squared)
                        except RuntimeWarning:
                            # Default to speed of light squared in the direction of displacement
                            displacement = particle2.position - particle1.position
                            direction = displacement / np.linalg.norm(displacement)
                            calculated_force = direction * self.c_squared if np.dot(direction,
                                                                                    displacement) > 0 else direction * -self.c_squared

                        # Update forces safely, handling overflow
                        try:
                            total_forces[i] += calculated_force
                            total_forces[i] = np.clip(total_forces[i], -self.c_squared, self.c_squared)
                        except RuntimeWarning:
                            total_forces[i] = np.sign(calculated_force) * self.c_squared

                        try:
                            total_forces[j] -= calculated_force
                            total_forces[j] = np.clip(total_forces[j], -self.c_squared, self.c_squared)
                        except RuntimeWarning:
                            total_forces[j] = np.sign(calculated_force) * -self.c_squared

        # Apply single-body forces like damping
        for i in range(n):
            particle = nodes[i][1]['particle']
            for force in self.forces:
                if isinstance(force, DampingForce):
                    calculated_force = force.calculate(particle)[:3]
                    total_forces[i] += calculated_force  # Apply damping force

        # Update velocities based on total forces and mass
        for i in range(n):
            particle = nodes[i][1]['particle']
            acceleration = total_forces[i] / particle['mass']
            particle.velocity += acceleration  # Update velocity


    def step(self):
        self.apply_forces()
        for _, data in self.kankei.network.nodes(data=True):
            particle = data['particle']
            # Update position based on velocity
            particle.update_position(dt=1)
        # self.kankei.visualizer.visualize_network(n=self.i)  # Visualize the updated network
        self.i += 1

    def run(self, steps=1000):
        for _ in range(steps):
            self.step()


if __name__ == "__main__":
    change_to_project_root()  # Adjust to your project's directory structure needs
    directory = "../../Obsidian"  # Example directory for friendster data
    print(os.listdir(directory))

    kankei = Kankei(image_directory='forced_social_network1')  # Initialize Kankei with a directory for visualization


    try:
        raise ValueError("Intentional Failure")  # Force a reload of the network
        kankei.load()  # Attempt to load an existing network
        friendsters = [data['friendster'] for node, data in kankei.network.nodes(data=True)]
        print(f'Loaded Kankei with {len(kankei.network.nodes())} nodes and {len(kankei.network.edges())} edges')
    except Exception as e:
        print(f"Error loading Kankei: {e}")
        brain_factory = BrainFactory(number_of_brains=24)  # Reduced number for testing
        friendster_factory = FriendsterFactory(directory, brain_factory)
        friendsters = list(friendster_factory)  # Generate friendsters
        kankei.create_network(friendsters)  # Create the network if not loadable


    kankei_force_simulation = KankeiForceSimulation(
        kankei)  # Initialize the kankei_force_simulation with the Kankei instance

    number_of_experiments = 10  # Number of total kankei_force_simulation steps to run
    for experiment_number in tqdm(range(number_of_experiments), "Simulating conversations"):
        kankei.save()  # Save the current state of the network
        kankei.simulate_conversations(number_of_cycles_to_simulate=20, reevaluate_every_n_cycles=10,
                                      number_of_conversations_per_cycle=10)
        # Run the physical force kankei_force_simulation for a predefined number of steps
        kankei_force_simulation.run(steps=24)
        # Visualization and sampling after conversation kankei_force_simulation
        sample_size = min(10, len(kankei.network.nodes()))  # Ensure there are enough nodes for sampling
        if sample_size > 0:
            kankei.visualizer.sample_and_visualize_subgraph(sample_size, experiment_number)

        # Optionally save individual friendster states
        for node in kankei.network.nodes():
            friendster = kankei.network.nodes[node]['friendster']
            friendster.save()  # Assuming Friendster class has a save method
