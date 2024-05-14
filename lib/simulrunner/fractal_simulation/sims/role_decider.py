import inspect
import random

from lib.simulrunner.fractal_simulation.sims import role_decision_strategies as decisions


class RoleDecider:
    def __init__(self, sim, strategy=None):
        self.sim = sim
        # Load all strategies that are subclasses of RoleStrategy
        self.available_strategies = [
            cls for name, cls in inspect.getmembers(decisions, inspect.isclass)
            if issubclass(cls, decisions.RoleStrategy) and cls is not decisions.RoleStrategy
        ]

        # Set a random strategy if none is provided
        self.strategy = strategy or random.choice(self.available_strategies)()

    def decide_role(self):
        self.strategy.decide_role(self.sim)

    def set_strategy(self, strategy):
        self.strategy = strategy
