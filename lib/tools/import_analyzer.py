import os
import re
from collections import Counter
from lib.tools.standard import *

# This regex pattern will match an entire import path
pattern = re.compile(r'(?:from\s+([\w\.]+)(?:\s+import\s+\w+)?|import\s+([\w\.]+))')


def find_python_files(directory):
    """
    This function will find all Python files in a given directory and return a list of their paths.
    """
    python_files = []
    for dirpath, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                python_files.append(os.path.join(dirpath, file))
    return python_files


def extract_imports(python_files):
    """
    This function will extract all imports from the list of Python files it's given, in full.
    """
    imports = []
    for file in python_files:
        with open(file, 'r', encoding='utf-8') as f:
            try:
                file_contents = f.read()
                matches = pattern.findall(file_contents)
                imports.extend([match[0] or match[1] for match in matches])
            except UnicodeDecodeError as e:
                dprint(e, f'on file: {file}, skipping')
    return imports


def count_imports(imports):
    """
    This function counts how many times each import comes up and returns a dictionary of counts.
    """
    return Counter(imports)


if __name__ == "__main__":
    change_to_project_root()
    # The directory to search in
    directory = 'lib'

    # Find Python files in the directory and its subdirectories
    python_files = find_python_files(directory)

    # Extract imports from the Python files
    imports = extract_imports(python_files)

    # Count how many times each import statement appears
    import_counts = count_imports(imports)

    # Sort the results by the counts in descending order
    sorted_import_counts = sorted(import_counts.items(), key=lambda x: x[1])

    # Print the sorted results
    for import_, count in sorted_import_counts:
        print(f'{import_}: {count}')