from lib.simulrunner.fractal_simulation.sims.action_decider import ActionDecider
from lib.simulrunner.fractal_simulation.sims.role_decider import RoleDecider


class Planner:
    def __init__(self, sim):
        self.sim = sim
        self.action_decider = ActionDecider(sim)  # Manage actions
        self.role_decider = RoleDecider(sim)  # Manage roles

    def __call__(self):
        self.plan_day()
        self.role_decider.decide_role()  # Decide which role to perform
        self.perform_role()
        self.action_decider.decide_actions()  # Decide actions based on the current role

    def plan_day(self):
        self.sim.status = "planning"
        print(f"{self.sim.name} is planning their day.")
        # Additional daily planning can be added here

    def perform_role(self):
        if self.sim.active_role:
            self.sim.active_role.perform()

    def set_role_strategy(self, strategy):
        self.role_decider.set_strategy(strategy)  # Change the role decision strategy

    def set_action_strategy(self, strategy):
        self.action_decider.set_strategy(strategy)  # Change the action decision strategy

