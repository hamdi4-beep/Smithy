import mvp1

filepath = "C:/Users/idlg3/OneDrive/Documents/Personal ZettelKasten/Scan Log - Starting 04-13-24.md"
time_period = 1
time_period_units = "days"
a_string = "S71"


# What items have been scanned? Return prefixes (also the UUID if duplicate prefixes)
def test_parse_scanlog_for_items_and_return_prefixes():
    output = mvp1.parse_scanlog_for_items_and_return_prefixes(filepath)
    assert output
    assert isinstance(output, list)
    # parses a scanlog (a markdown file) for urls, parses the urls and gets the
    # UUID and prefix for each scan
    # returns a list of prefixes


# How many times has an item been scanned in a given time period?
def test_scan_frequency():
    output = mvp1.get_scan_frequency(filepath, time_period, time_period_units)
    assert output
    assert isinstance(output, int)


# How many items did I scan in a given period?
def test_scan_history():
    output = mvp1.get_scan_history(filepath, time_period, time_period_units)
    assert output
    assert isinstance(output, int)


# What is the item that corresponds with the prefix?
def test_get_item_name():
    output = mvp1.get_item_name(a_string)
    assert output
    assert isinstance(output, str)


# What items have been scanned? Return the actual title of the card and/or the digital entry
def test_parse_scanlog_for_items_and_return_titles_or_filepaths():
    output = mvp1.parse_scanlog_for_items_and_return_titles_or_filepaths(filepath)
    assert output
    assert isinstance(output, list)
