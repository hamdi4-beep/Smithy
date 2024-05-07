from lib.charmed.fractal_simulation.events import EventScheduler
from lib.charmed.fractal_simulation.sims.other import Role
from lib.charmed.fractal_simulation.sims.sim_state_manager import SimStateManager
from lib.charmed.fractal_simulation.sims.sim_time import SimTime
from lib.charmed.fractal_simulation.sims.sim import Sim


def work():
    print("Working..")


class FractalTimeSimulator:
    def __init__(self):
        self.sims = [Sim("Susie")]
        self.state_manager = SimStateManager()
        self.scheduler = EventScheduler()
        self.current_time = SimTime(1, 0, 0)  # Start at day 1, 00:00

    def simulate_to_date(self, target_time):
        while self.current_time.compare(target_time) < 0:
            for sim in self.sims:
                sim.run_daily_routine()
                self.state_manager.save_state(sim, self.current_time)
            self.scheduler.execute_events(self.current_time)
            self.current_time.advance(minutes=30)  # Advance time in 30-minute increments

        print(f"Reached {target_time}, simulation complete.")


if __name__ == "__main__":
    # Initialize and run the simulation to a specific day and time
    simulator = FractalTimeSimulator()
    target_simulation_time = SimTime(311, 8, 0)  # Target day 311, 08:00
    simulator.simulate_to_date(target_simulation_time)