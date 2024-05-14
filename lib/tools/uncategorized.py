import string


def dictionary_in_list_matching_value(target_value, dictionary_list, item_key='var'):
    """
    Generator

    Yield the first dictionary in dictionary_list list where dictionary_list[item_key] matches target_value.

    target_value : str
        The name of the parameter / variable to match.

    dictionary_list : list of dict
        A list of dictionaries, each containing 'type' and 'var' keys.

    Yields a dictionary from dictionary_list where 'var' matches target_value.
    If no match is found, return None.
    """
    yield next((item for item in dictionary_list if item[item_key] == target_value), None)


def letter_generator(letter: str, exclusion_list: str = None):
    if exclusion_list is None:
        exclusion_list = []
    alphabet = string.ascii_lowercase
    start_index = alphabet.index(letter.lower())
    # We use a while loop rather than a for loop
    # because we're starting back at the beginning once
    # we reach the end
    while True:
        for i in range(start_index, len(alphabet)):
            if alphabet[i] not in exclusion_list:
                yield alphabet[i]
        start_index = 0  # Restart from the beginning of the alphabet


def is_iterable(an_object):
    try:
        iter(an_object)
        return True
    except TypeError as te:
        return False
