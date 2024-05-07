class SimTime:
    def __init__(self, day, hour, minute):
        self.day = day
        self.hour = hour
        self.minute = minute

    def __str__(self):
        return f"{self.day}.{self.hour:02d}.{self.minute:02d}"

    def advance(self, minutes=0, hours=0, days=0):
        self.minute += minutes
        if self.minute >= 60:
            self.hour += self.minute // 60
            self.minute = self.minute % 60

        self.hour += hours
        if self.hour >= 24:
            self.day += self.hour // 24
            self.hour = self.hour % 24

        self.day += days

    def compare(self, other):
        if (self.day, self.hour, self.minute) < (other.day, other.hour, other.minute):
            return -1
        elif (self.day, self.hour, self.minute) > (other.day, other.hour, other.minute):
            return 1
        else:
            return 0

    def copy(self):
        return SimTime(self.day, self.hour, self.minute)
