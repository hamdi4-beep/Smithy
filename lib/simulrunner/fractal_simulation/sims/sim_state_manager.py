class SimStateManager:
    def __init__(self):
        # Stores the state history for each sim keyed by sim name and then by date
        self.history = {}

    def save_state(self, sim, date):
        """
        Save the state of a sim at a given date.
        :param sim: The Sim object to save state for.
        :param date: The date (or kankei_force_simulation time) at which to save the state.
        """
        if sim.name not in self.history:
            self.history[sim.name] = {}
        # Serialize the Sim's state into a dictionary and store it
        self.history[sim.name][date] = sim.serialize_state()

    def load_state(self, sim, date):
        """
        Load and apply the state of a sim at a given date.
        :param sim: The Sim object to load state into.
        :param date: The date (or kankei_force_simulation time) from which to retrieve the state.
        :return: True if the state was successfully found and loaded, False otherwise.
        """
        if sim.name in self.history and date in self.history[sim.name]:
            sim.deserialize_state(self.history[sim.name][date])
            return True
        return False

    def get_state(self, sim_name, date):
        """
        Retrieve the state of a sim at a specific date without applying it to a Sim object.
        :param sim_name: The name of the Sim.
        :param date: The date (or kankei_force_simulation time) to retrieve the state.
        :return: The state dictionary if found, None otherwise.
        """
        if sim_name in self.history and date in self.history[sim_name]:
            return self.history[sim_name][date]
        return None
