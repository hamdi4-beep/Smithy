import random

from lib.simulrunner.fractal_simulation.sims.other import Need, Want, Goal, Role
from lib.simulrunner.fractal_simulation.sims.sim import Sim


class SimFactory:
    def __init__(self, num_sims):
        self.num_sims = num_sims
        self.names = ["Alice", "Bob", "Charlie", "Dana", "Eli", "Fiona", "George", "Hannah"]
        # Assume that Needs, Wants, Goals, and Roles are defined similarly to those mentioned in the Sim class and can be instantiated similarly.

    def __iter__(self):
        return self

    def __next__(self):
        if self.num_sims <= 0:
            raise StopIteration
        self.num_sims -= 1

        name = random.choice(self.names)
        sim = Sim(name)

        # Randomize needs
        sim.needs = [Need("hunger", random.randint(20, 80), 5), Need("rest", random.randint(40, 90), -10)]

        # Randomize wants
        sim.wants = [Want("go to the gym", random.randint(10, 100))]

        # Randomize goals
        sim.goals = [Goal("become manager", 1)]

        # Optionally, you could define a list of roles and add them randomly
        possible_roles = ['Teacher', 'Engineer', 'Doctor', 'Artist']
        for role_title in possible_roles:
            # Assuming Role is a class that requires a title and has an attribute 'priority'
            if random.choice([True, False]):  # Randomly decide whether to add this role
                role = Role(title=role_title, priority=random.randint(1, 10))
                sim.add_role(role)

        # Randomly assign a planner strategy if applicable
        # Assuming strategies are defined in a module and can be set through planner
        # strategy_module = lib.charmed.fractal_simulation.sims.role_decision_strategies
        # strategies = [strategy for strategy in strategy_module]
        # random_strategy = random.choice(strategies)
        # sim.change_role_strategy(random_strategy)

        return sim