import os

import bs4

from lib.tools.file_tools.files import change_to_project_root, quickwrite

PAGES_FILEPATH = "tmp/pages/"


def load_soups():
    files = os.listdir(PAGES_FILEPATH)
    # print(files)
    for file_name in files:
        if file_name.endswith(".html"):
            filepath = os.path.join(PAGES_FILEPATH, file_name)
            with open(filepath, 'r', encoding='utf-8') as f:
                contents = f.read()
            try:
                soup = bs4.BeautifulSoup(contents, 'html.parser')
                yield soup
            except Exception as e:
                print(e)
                print(f"Dafuq is up with {filepath}?")


def main():
    for soup in load_soups():
        text_to_write = f'{soup.text}\n====\n'
        try:
            quickwrite(text_to_write, 'soup_text.txt', append=True)
        except Exception as e:
            print(e)


if __name__ == '__main__':
    change_to_project_root()
    main()
