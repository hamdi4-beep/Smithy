from functools import wraps


def validate_time_units(func):
    @wraps(func)
    def wrapper(self, item, time, time_units):
        if not isinstance(time, int):
            raise ValueError("Time must be an integer.")
        time_units_lower = time_units.lower()
        if time_units_lower not in {'seconds', 'minutes', 'hours', 'days', 'weeks', 'months', 'years'}:
            raise ValueError(
                f"Invalid time unit '{time_units}'. Valid units are: seconds, minutes, hours, days, weeks, months, years")
        return func(self, item, time, time_units_lower)

    return wrapper
