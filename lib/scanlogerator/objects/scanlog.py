from lib.kaizen.decorators.kaizenify import kaizenify
from lib.scanlogerator.decorators import validate_time_units


class ScanLog:
    def __init__(self, list_of):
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
