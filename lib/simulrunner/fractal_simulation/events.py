class Event:
    def __init__(self, sim_time, function, description):
        self.sim_time = sim_time
        self.function = function
        self.description = description

class EventScheduler:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)
        self.events.sort(key=lambda x: x.sim_time.day)

    def execute_events(self, current_time):
        while self.events and self.events[0].sim_time.compare(current_time) <= 0:
            event = self.events.pop(0)
            event.function()
            print(f"Event on {event.sim_time}: {event.description}")

