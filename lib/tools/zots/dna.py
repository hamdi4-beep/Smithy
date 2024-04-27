class DNA:
    def __init__(self, initial_state: dict = None, template_name='default name'):
        if initial_state is None:
            initial_state = {}
        self._states = [initial_state]
        self.time = 0
        self.template_name = template_name

    # defining the property state
    @property
    def state(self, time=None):
        if time is None:
            return self._states[self.time]
        else:
            return self._states[time]

    def update_state(self, new_state: dict):
        self._states.append(new_state)
        self.time += 1
        return self.state
