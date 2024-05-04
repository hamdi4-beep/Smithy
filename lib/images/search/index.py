import json
import os

from lib.constants import output_images_folder
from tqdm import tqdm

from lib.images.search.util import (extract_invoke_data,
                                    get_invoke_metadata,
                                    clean_delimited_list,
                                    get_shortcut_target)


class InvokeAIImageIndex:
    def __init__(self, directory=output_images_folder, var_location='var'):
        """
        Initialize the ImageIndexer.
        """
        self.directory = directory
        self.var_location = var_location
        self.indexed_ids = self.load_indexed_ids()
        self.positive_index = self.load_index('positive_index')
        self.meta_index = self.load_index('meta_index')

    def load_indexed_ids(self):
        """
        Load indexed IDs from file.
        """
        try:
            with open(os.path.join(self.var_location, 'indexed_ids.json'), 'r') as f:
                return set(json.load(f))
        except FileNotFoundError:
            print("No indexed Ids found, starting from scratch")
            return set()

    def load_index(self, name):
        """
        Load a specific index by name.
        """
        filepath = os.path.join(self.var_location, f'{name}.json')
        try:
            with open(filepath, 'r') as f:
                index = json.load(f)
            for key in list(index.keys()):
                index[key] = set(index[key])
            return index
        except FileNotFoundError:
            print(f"{name} not found, starting new.")
            return {}

    def dump_index(self, index, name):
        """
        Dump the given index to a JSON file.
        """
        filepath = os.path.join(self.var_location, f'{name}.json')
        with open(filepath, 'w') as f:
            json.dump({k: list(v) for k, v in index.items()}, f, indent=4)

    def index_images(self, restart: bool = False, command_line=False):
        """
        Main method to index images.
        """
        for root, _, files in os.walk(self.directory, followlinks=True):
            if command_line:
                iterate_over = tqdm(files, desc="Indexing Files")
            else:
                iterate_over = files
            for filename in iterate_over:
                if filename in self.indexed_ids and not restart:
                    continue
                filepath = os.path.join(root, filename)
                if filename.endswith('.lnk'):
                    filepath = get_shortcut_target(filepath)
                    filename = os.path.split(filepath)[-1]
                invoke_metadata = get_invoke_metadata(filepath)
                if not invoke_metadata:
                    continue
                self.process_file(filepath, filename)

        self.dump_index(self.positive_index, 'positive_index')
        self.dump_index(self.meta_index, 'meta_index')
        self.dump_index({"indexed_ids": list(self.indexed_ids)}, 'indexed_ids')

    def process_file(self, filepath, filename):
        """
        Process a single file for indexing.
        """
        invoke_metadata = get_invoke_metadata(filepath)
        if not invoke_metadata:
            return
        invoke_data = extract_invoke_data(invoke_metadata)
        keywords = clean_delimited_list(invoke_data['positive_prompt'])
        for keyword in keywords:
            self.positive_index.setdefault(keyword, set()).add(filename)
            self.update_meta_index(keyword)
        self.indexed_ids.add(filename)

    def update_meta_index(self, sentence):
        """
        Update meta index based on a sentence from the positive index.
        """
        for word in sentence.split():
            self.meta_index.setdefault(word, set()).add(sentence)

    def build_meta_index(self):
        """
        Build meta index from the positive index.
        """
        for sentence in self.positive_index.keys():
            self.update_meta_index(sentence)


if __name__ == "__main__":
    var_location = '../../../var'
    indexer = InvokeAIImageIndex(output_images_folder, var_location)
    indexer.index_images(restart=True, command_line=True)
