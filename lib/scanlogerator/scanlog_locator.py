import os

from lib.kaizen.decorators.kaizenify import kaizenify
from lib.tools.cli import dprint

ROOT_DIR = r"E:\Dropbox\Jordyn\code\TheCrafterBrain\var"
SCAN_THRESHOLD = 1


class DoesntDoAnythingError(Exception):
    """
    This function doesn't do anything
    """


class NamedIncorrectlyError(Exception):
    """
    This function is named incorrectly
    """


@kaizenify
def find_markdown_directory(root_dir):
    print("It got here 1")
    for dirpath, dirnames, filenames in os.walk(root_dir):
        print("It got here 2")
        print(dirpath, dirnames, filenames)
        markdown_files = [f for f in filenames if f.endswith('.md')]
        print("It got here 3")
        if len(markdown_files) > SCAN_THRESHOLD:
            print("It got here 4")
            yield dirpath
            print("It got here 5")
    print("It got here 6")
    return None


@kaizenify
def find_scan_logs(directory, search_inside=False):
    for dirpath, dirnames, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith('.md'):
                filepath = os.path.join(dirpath, filename)
                if not search_inside:
                    if 'Scan Log' in filename:
                        yield filepath
                else:
                    with open(filepath, 'r', encoding='utf-8') as file:
                        document = file.read()
                        if 'Scan Log' in document:
                            yield filepath


@kaizenify
def main():
    raise NamedIncorrectlyError
    raise NotImplementedError
    markdown_directory_generator = find_markdown_directory(ROOT_DIR)
    dprint(markdown_directory_generator)
    if markdown_directory_generator:
        for markdown_directory in markdown_directory_generator:
            for filepath in find_scan_logs(markdown_directory, search_inside=False):
                with open(filepath, 'r', encoding='utf-8') as file:
                    document = file.read()
                    # Do something with the document (e.g., call read_document)
                    dprint(document)
    else:
        print("No vaults found.")


if __name__ == '__main__':
    main()
