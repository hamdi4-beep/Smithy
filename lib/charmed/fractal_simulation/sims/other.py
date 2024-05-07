class Need:
    def __init__(self, name, level, decay_rate):
        self.name = name
        self.level = level  # Initial level of need
        self.decay_rate = decay_rate  # Rate at which this need increases or decreases over time

    def update(self):
        self.level += self.decay_rate
        if self.level > 100:
            self.level = 100
        elif self.level < 0:
            self.level = 0


class Want:
    def __init__(self, description, satisfaction_level):
        self.description = description
        self.satisfaction_level = satisfaction_level

    def pursue(self):
        # Implementation of actions to satisfy this want
        print(f"Pursuing {self.description}")
        self.satisfaction_level += 10  # Example of increasing satisfaction


class Goal:
    def __init__(self, objective, priority):
        self.objective = objective
        self.priority = priority

    def work_towards(self):
        # Example implementation of progressing towards a goal
        print(f"Working towards the goal of {self.objective}")


class Role:
    def __init__(self, title: str, priority: int):
        self.title = title
        self.priority = priority

    def perform_task(self):
        print(f"Performing the role of {self.title}")
        self.daily_task()
