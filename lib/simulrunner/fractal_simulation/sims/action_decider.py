import inspect
import random

import lib.simulrunner.fractal_simulation.sims.action_decision_strategies as decisions


class ActionDecider:
    def __init__(self, sim, strategy=None):
        self.sim = sim
        # Load all strategies that are subclasses of DecisionStrategy
        self.available_strategies = [
            cls for name, cls in inspect.getmembers(decisions, inspect.isclass)
            if issubclass(cls, decisions.DecisionStrategy) and cls is not decisions.DecisionStrategy
        ]

        # Set a random strategy if none is provided
        self.strategy = strategy or random.choice(self.available_strategies)()

    def decide_actions(self):
        self.strategy.decide(self.sim)

    def set_strategy(self, strategy):
        self.strategy = strategy
