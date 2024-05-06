from lib.tools.standard import *


def extract_data(line):
    """
    Example Line:
    P = Pain (Scale of 1-10, where 10 is the most severe physical pain)
    :param line: see above example
    :return: letter, word, description
    :rtype: tuple
    """
    # Split the string based on the equals sign.
    equation_parts = line.split('=')

    # Extract the letter (which is before the equals sign).
    letter = equation_parts[0].strip()

    # Extract the variable name and the scale description (which are after the equals sign).
    word_and_description = equation_parts[1].strip()

    # If there's an opening bracket '(', we know there's a scale description to extract.
    if '(' in word_and_description:
        word, description = word_and_description.split('(', 1)

        # The split function leaves an opening bracket at the end of the 'description' string.
        # Remove the closing bracket from the description.
        description = description.rstrip(')')

    else:  # If there's no opening bracket, then there's no scale description.
        word = word_and_description
        description = None  # Set the description to None as it doesn't exist in the string.

    # Return the letter, word, and description as a tuple.
    return letter, word, description


def interactive_data_exploration(letters, descriptions):
    print(letters, descriptions)
    for letter in letters:
        print(f"{letter}: {letters[letter]}")
        word = input("Pick a word from the list: ").title()
        if word in descriptions:
            for description in descriptions[word]:
                print(description)


if __name__ == '__main__':
    path = os.path.join(relative_project_temp_path())
    harmed_filepath = os.path.join(path, 'HARM.txt')
    descriptions = defaultdict(list)
    letters = defaultdict(list)

    with open(harmed_filepath, 'r') as f:
        content = f.read()

    lines = content.split('\n')
    lines = [line for line in lines if not line.startswith('`')]
    lines = [line for line in lines if 'NewWord' not in line]
    lines = [line for line in lines if '=' in line]
    for line in lines:
        letter, word, description = extract_data(line)
        letters[letter].append(word)
        descriptions[word].append(description)
    dprint(letters, is_json=True)
    dump_json(letters, filename='letters.json', path=path)
    dprint(descriptions, is_json=True)
    dump_json(descriptions, filename='descriptions.json', path=path)
    # interactive_data_exploration(letters, descriptions)
