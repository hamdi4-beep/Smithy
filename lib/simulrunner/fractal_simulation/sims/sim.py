from lib.simulrunner.fractal_simulation.sims.other import Want, Need, Goal
from lib.simulrunner.fractal_simulation.sims.planner import Planner


class Sim:
    def __init__(self, name):
        self.name = name
        self.roles = []
        self.active_role = None
        self.needs = [Need("hunger", 50, 5), Need("rest", 80, -10)]
        self.wants = [Want("go to the gym", 50)]
        self.goals = [Goal("become manager", 1)]
        self.location = "home"
        self.status = "idle"
        self.planner = Planner(self)  # Each Sim has a Planner

    def add_role(self, role):
        self.roles.append(role)
        self.roles.sort(key=lambda r: r.priority, reverse=True)  # Sort roles by priority

    def run_daily_routine(self):
        self.planner()  # Execute daily routine using the Planner

    def change_role_strategy(self, strategy):
        self.planner.set_role_strategy(strategy)  # Change the decision-making strategy

    def change_action_strategy(self, strategy):
        self.planner.set_action_strategy()  # Change the decision-making strategy

    def serialize_state(self):
        print(f'{self.name} has not been saved due to lack of implementation')
