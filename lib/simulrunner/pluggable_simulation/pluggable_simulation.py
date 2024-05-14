import queue
import threading


class Actor(threading.Thread):
    def __init__(self, name, location):
        super().__init__()
        self.name = name
        self.location = location
        self.state = {}
        self.messages = queue.Queue()
        self.daemon = True
        self.start()

    def run(self):
        while True:
            message = self.messages.get()
            if message == 'stop':
                break
            action, data = message
            self.process(action, data)

    def send(self, action, data):
        self.messages.put((action, data))

    def process(self, action, data):
        raise NotImplementedError("Each actor must implement the 'process' method.")

    def stop(self):
        self.send('stop', None)


class IndividualActor(Actor):
    def process(self, action, data):
        if action == 'update_weather':
            self.state['weather'] = f"Simulated weather in {self.location}: {data}"
        elif action == 'update_traffic':
            time = data
            self.state['traffic'] = f"Simulated traffic in {self.location} at {time}: Heavy"
        print(f"{self.name} in {self.location} state updated: {self.state}")


class SimulationState:
    def __init__(self):
        self._state = {}

    def __getitem__(self, key):
        return self._state.get(key, None)

    def __setitem__(self, key, value):
        self._state[key] = value

    def __repr__(self):
        return str(self._state)


class SimulationEngine:
    def __init__(self):
        self.actors = {}
        self.state = SimulationState()

    def register_actor(self, key, actor):
        self.actors[key] = actor()

    def send_message(self, key, message):
        if key in self.actors:
            self.actors[key].send(message)
        else:
            print("No actor found for the given key")

    def stop_all(self):
        for actor in self.actors.values():
            actor.stop()


if __name__ == "__main__":
    engine = SimulationEngine()

    # Register components
    engine.register_component('weather', WeatherSimulation)
    engine.register_component('traffic', TrafficSimulation)

    # Run simulations
    print(engine.run_simulation('weather', 'New York'))
    print(engine.run_simulation('traffic', 'Los Angeles'))
