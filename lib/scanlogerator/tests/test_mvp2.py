import mvp2
import pytest
from mvp2 import ScanLog

item = "potato"
entries = ["4", "5", "6", "7"]
scanlog = ScanLog(entries)
time = 6
time_units = "months"


def test_validate_time_units_invalid_time():
    scanlog = ScanLog(entries=[])
    with pytest.raises(ValueError):
        scanlog.get_item_frequency(item="potato", time="six", time_units="days")


def test_validate_time_units_valid_time():
    output = mvp2.ScanLog.get_item_frequency(scanlog, item, time, time_units)
    assert output
    assert isinstance(output, int)


def test_validate_time_units_invalid_units():
    scanlog = ScanLog(entries=[])
    with pytest.raises(ValueError):
        scanlog.get_item_frequency(item="potato", time=6, time_units="barbie")


def test_validate_time_units_valid_units():
    output = mvp2.ScanLog.get_item_frequency(scanlog, item, time, time_units)
    assert output
    assert isinstance(output, int)


# gets item frequency
def test_item_frequency():
    output = mvp2.ScanLog.get_item_frequency(scanlog, item, time, time_units)
    assert output
    assert isinstance(output, int)


# gives report with prefixes, UUID and the number of times they were scanned
def test_give_prefix_report():
    output = mvp2.ScanLog.give_prefix_report(scanlog)
    assert output
    assert isinstance(output, dict)


# gets scan frequency for a specific item in a specific time period
def test_get_scan_frequency():
    output = mvp2.ScanLog.get_scan_frequency(scanlog, item)
    assert output
    assert isinstance(output, int)


# gives you the number of scans you've done in a given time period
def test_get_number_of_scans():
    output = mvp2.ScanLog.get_number_of_scans(scanlog)
    assert output
    assert isinstance(output, int)


# gives you the name of an item after getting its scan
def test_get_item_name():
    output = mvp2.ScanLog.get_item_name(scanlog, item)
    assert output
    assert isinstance(output, str)


# gives report with name of item/filepath to the digital entry,
# instead of prefix or UUID, as well as the number of times scanned
def test_give_filename_report():
    output = mvp2.ScanLog.give_filename_report(scanlog)
    assert output
    assert isinstance(output, str)
