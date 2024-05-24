from copy import deepcopy

from lib.aery.friendsters.friendster_factory import FriendsterFactory
from lib.kankei.kankei import Kankei
from lib.physics.forces import GravitationalForce, ElectromagneticForce, StrongNuclearForce, HigherStrongerFasterForce, \
    SpringForce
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
        ]
        self.default_value = 691  # Completely arbitrary number

    def apply_forces(self):
        """
        Calculate and apply forces to each particle in the network using multiple force types.
        This method now uses a structure that respects Newton's third law more directly
        and manages single-body forces more efficiently.
        """
        nodes = list(self.kankei.network.nodes(data=True))
        n = len(nodes)
        total_forces = np.zeros((n, 3))  # Assume 3D forces
        force_directions = [[] for _ in range(n)]  # List to store directions of forces for each particle

        # Calculate pairwise forces
        for i in range(n):
            for j in range(i + 1, n):
                particle1 = nodes[i][1]['particle']
                particle2 = nodes[j][1]['particle']
                for force in self.forces:
                    if isinstance(force, (
                            GravitationalForce, ElectromagneticForce, SpringForce)):
                        try:
                            calculated_force = force.calculate(particle1, particle2).to_numpy()[:3]
                            force_direction = calculated_force / np.linalg.norm(
                                calculated_force)  # Calculate force direction
                        except RuntimeWarning:
                            # Default to speed of light squared in the direction of displacement
                            displacement = (particle2.position - particle1.position).to_numpy()
                            direction = displacement / np.linalg.norm(displacement)
                            calculated_force = direction * self.default_value if np.dot(direction,
                                                                                        displacement) > 0 else direction * -self.default_value
                            force_direction = calculated_force / np.linalg.norm(
                                calculated_force)  # Calculate force direction

                        # Update forces and directions
                        total_forces[i] += calculated_force
                        total_forces[j] -= calculated_force
                        force_directions[i].append(force_direction)
                        force_directions[j].append(-force_direction)


        # Update velocities based on total forces and mass
        for i in range(n):
            particle = nodes[i][1]['particle']
            friendster = nodes[i][1]['friendster']
            acceleration = total_forces[i] / particle['mass']
            particle.velocity += acceleration  # Update velocity

            # Split particle if it's pulled in multiple distinct directions
            if len(set(tuple(direction) for direction in force_directions[i])) > 1:
                new_particle = deepcopy(particle)  # Create a copy of the current particle
                new_particle.velocity = np.zeros(3)  # Reset velocity of the new particle

                # Assign velocities based on force directions
                for force_dir in force_directions[i]:
                    new_velocity = deepcopy(particle.velocity.to_numpy())  # Copy original velocity
                    velocity_offset = np.linalg.norm(particle.velocity.to_numpy()) * force_dir
                    new_velocity += velocity_offset  # Add force direction velocity component
                    self.kankei.add_friendster(deepcopy(friendster),
                                               deepcopy(new_particle))  # Add new particle to the network


    def step(self):
        self.apply_forces()
        for _, data in self.kankei.network.nodes(data=True):
            particle = data['particle']
            # Update position based on velocity
            particle.update_position(dt=10_000)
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
        raise ValueError(
            "Intentional Failure: Loading results in null valued particles which don't move")  # Force a reload of the network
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

    number_of_experiments = 100  # Number of total kankei_force_simulation steps to run
    for experiment_number in tqdm(range(number_of_experiments), "Simulating conversations"):
        kankei.save()  # Save the current state of the network
        kankei.simulate_conversations(number_of_cycles_to_simulate=20, reevaluate_every_n_cycles=10,
                                      number_of_conversations_per_cycle=10)
        # Run the physical force kankei_force_simulation for a predefined number of steps
        kankei_force_simulation.run(steps=240)
        # Visualization and sampling after conversation kankei_force_simulation
        sample_size = min(10, len(kankei.network.nodes()))  # Ensure there are enough nodes for sampling
        if sample_size > 0:
            kankei.visualizer.sample_and_visualize_subgraph(sample_size, experiment_number)

        # Optionally save individual friendster states
        for node in kankei.network.nodes():
            friendster = kankei.network.nodes[node]['friendster']
            friendster.save()  # Assuming Friendster class has a save method
