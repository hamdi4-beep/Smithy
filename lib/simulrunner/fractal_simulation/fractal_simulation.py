from lib.simulrunner.fractal_simulation.events import EventScheduler
from lib.simulrunner.fractal_simulation.sims.sim_factory import SimFactory
from lib.simulrunner.fractal_simulation.sims.sim_state_manager import SimStateManager
from lib.simulrunner.fractal_simulation.sims.sim_time import SimTime




class FractalTimeSimulator:
    def __init__(self, num_sims=1):
        sim_factory = SimFactory(num_sims)
        self.sims = [sim for sim in sim_factory]  # Generate a specified number of Sims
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
    num_sims = 5  # Specify the number of Sims you want to simulate
    simulator = FractalTimeSimulator(num_sims)
    target_simulation_time = SimTime(311, 8, 0)  # Target day 311, 08:00
    simulator.simulate_to_date(target_simulation_time)
