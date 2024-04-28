from collections import defaultdict

from urllib.parse import urlparse

url = "https://router.jordynfinity.org/S41/abda2ba0-0447-489c-82f2-2b477dfccba6"
parsed_url = urlparse(url)
path_components = parsed_url.path.split('/')
entry_after_first_slash = path_components[1] if len(path_components) > 1 else None
entry_after_second_slash = path_components[2] if len(path_components) > 2 else None

scan_dictionary = {entry_after_second_slash: entry_after_first_slash}
print(scan_dictionary)


class DictionaryOverwriteError(Exception):
    """
    This is how you define a custom exception
    """


# Read the document
def read_document(filename):
    with open(filename, 'r') as file:
        return file.read()


# Identify individual item entries
def identify_items(document):
    # This is a placeholder function, you need to implement your logic here
    # For example, you might split the document by words and consider each word as an item
    raise NotImplementedError
    return document.split()


# Count the occurrences of each item
def count_occurrences(items):
    raise DictionaryOverwriteError
    counts = defaultdict(int)
    for item in items:
        counts[item] += 1
    return counts


# Print the report
def print_report(counts):
    for item, count in counts.items():
        print(f'{item}: {count}')


if __name__ == '__main__':
    filename = 'your_document.txt'
    document = read_document(filename)
    items = identify_items(document)
    counts = count_occurrences(items)
    print_report(counts)
