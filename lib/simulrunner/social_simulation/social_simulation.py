from lib.aery.friendsters.friendster_factory import FriendsterFactory
from lib.simulrunner.simulation.physics.forces import GravitationalForce, ElectromagneticForce, StrongNuclearForce, \
    HigherStrongerFasterForce, SpringForce, DampingForce
from lib.tools.graphs.kankei import Kankei
from lib.tools.standard import *


class KankeiForceSimulation:
    def __init__(self, kankei_instance, output_path="now"):
        self.kankei = kankei_instance
        # Ensure the output path exists and is set up correctly.
        self.output_path = make_path_exist(relative_project_temp_path(), 'simulation', output_path)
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

    def calculate_force(self, particle1, particle2):
        displacement = particle2.position - particle1.position
        distance = np.linalg.norm(displacement)
        if distance == 0:
            return np.zeros(3)
        force_magnitude = -1 / distance ** 2  # Simplified inverse square law
        force_direction = displacement / distance
        return force_direction * force_magnitude

    def apply_forces(self):
        """
        Calculate and apply forces to each particle in the network using multiple force types.
        """
        for node1, data1 in self.kankei.network.nodes(data=True):
            for node2, data2 in self.kankei.network.nodes(data=True):
                if node1 != node2:
                    particle1 = data1['particle']
                    particle2 = data2['particle']
                    total_force = np.zeros(3)
                    for force in self.forces:
                        total_force += force.calculate(particle1, particle2)
                    # Update velocity based on total force applied
                    acceleration = total_force / particle1['mass']
                    particle1['velocity'] += acceleration  # Assuming dt=1 for simplicity

    def step(self):
        self.apply_forces()
        for _, data in self.kankei.network.nodes(data=True):
            particle = data['particle']
            # Update position based on velocity
            particle['position'] += particle['velocity']
        self.kankei.visualizer.visualize_network(n=self.i)  # Visualize the updated network
        self.i += 1

    def run(self, steps=1000):
        for _ in tqdm(range(steps)):
            self.step()


if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=24)  # Assuming a reduced number for testing
    friendster_factory = FriendsterFactory(directory, brain_factory)
    kankei = Kankei(image_directory='forced_social_network1')  # Initialize the Kankei class
    friendsters = list(friendster_factory)  # Create a list of Friendsters from the factory
    try:
        kankei.load()
        print(f'Loaded Kankei with {len(kankei.network.nodes())} nodes and {len(kankei.network.edges())} edges')
    except Exception as e:
        kankei.create_network(friendsters)  # Create the network with the Friendsters

    number_of_experiments = 10  # Assuming a reduced number for quicker demonstration
    for experiment_number in tqdm(range(number_of_experiments), "Simulating conversations"):
        kankei.save()
        kankei.simulate_conversations(number_of_cycles_to_simulate=20, reevaluate_every_n_cycles=10,
                                      number_of_conversations_per_cycle=10)

        # Sample and visualize a subgraph of 10 Friendsters, stable sampling
        sample_size = min(10, len(kankei.network.nodes()))  # Ensure there are enough nodes
        if sample_size > 0:
            kankei.visualizer.sample_and_visualize_subgraph(sample_size, experiment_number)

        # Save the brains
        for node in kankei.network.nodes():
            friendster = kankei.network.nodes[node]['friendster']
            friendster.save()
