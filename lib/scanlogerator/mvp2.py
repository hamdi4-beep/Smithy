from functools import wraps

from lib.kaizen.decorators.main import kaizenify


class NotImplementedError(Exception):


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


class ScanLog:
    raise NotImplementedError

    def __init__(self, entries):
        self.entries = entries

    @kaizenify
    @validate_time_units
    def get_item_frequency(self, item: str, time: int, time_units: str) -> int:
        """
        takes an item, parses the scan log, gives you how many times that item has been scanned in a given time period
        :param item: The item you want metrics on
        :param time: The amount of time you want
        :param time_units: The unit of time you want
        :return: the number of times the item has been scanned in a given time period
        """
        raise NotImplementedError
        return 10

    # gives report
    def give_prefix_report(self):
        """
        Parses the scanlog, gives you a report of everything scanned and how many times by prefix/and/or UUID
        :return: PrefixReport
        """
        raise NotImplementedError
        return {"A37": 2, "A47": 1, "S71": 5}

    def get_scan_frequency(self, item):
        raise NotImplementedError
        return 5

    def get_number_of_scans(self):
        raise NotImplementedError
        return 5

    def get_item_name(self, item):
        raise NotImplementedError
        return "potato"

    def give_filename_report(self):
        raise NotImplementedError
        return "string"


class ScanLogEntry:
    def __init__(self, prefix, UUID, itemname):
        self.prefix = prefix
        self.UUID = UUID
        self.item = itemname

    raise NotImplementedError


if __name__ == "__main__":
    scan_log = ScanLog()
