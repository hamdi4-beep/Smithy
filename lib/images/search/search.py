import functools
import os

from tqdm import tqdm

from lib.images.search.index import InvokeAIImageIndex
from lib.images.search.util import create_shortcut, clean_delimited_list

output_images_folder = 'C:/Users/total/invokeai/outputs/images'


class SearchEngine:
    def __init__(self, var_location='var'):
        self.image_index = InvokeAIImageIndex(var_location=var_location)
        self.positive_index = self.image_index.positive_index
        self.meta_index = self.image_index.meta_index

    async def search(self, search_string):
        keywords = clean_delimited_list(search_string)
        found = set()
        results = self.build_result_set(keywords)
        if not results:
            return found
        intersection = functools.reduce(lambda x, y: x & y, results.values())
        found.update(intersection)
        return found

    def build_result_set(self, keywords):
        results = {}

        for keyword in keywords:
            if keyword in self.meta_index:
                positive_index_keys = self.meta_index[keyword]
                for positive_index_key in positive_index_keys:
                    if keyword in results:
                        results[keyword].update(self.positive_index[positive_index_key])
                    else:
                        results[keyword] = self.positive_index[positive_index_key]
            else:
                print(f'Keyword:{keyword} not in index, skipping')
        return results

    def manage_shortcut_folder(self, keywords, found):
        new_folder_name = ' '.join(keywords).title()
        new_folder_path = os.path.join(output_images_folder, 'Shortcut Library', new_folder_name)
        try:
            if not os.path.exists(new_folder_path):
                os.makedirs(new_folder_path)
        except Exception as e:
            print(e)
        print(f'{len(found)} images matching all criteria have been found')
        for filepath in tqdm(found):
            filename = os.path.split(filepath)[-1] + '.lnk'
            shortcut_path = os.path.join(new_folder_path, filename)
            if os.path.isfile(shortcut_path):
                continue
            create_shortcut(shortcut_path, filepath)
        print(f'Files placed in {new_folder_path}')


if __name__ == "__main__":
    var_location = '../../../var'
    search_engine = SearchEngine()
    search_string = input("Search for keywords seperated by commas:")
    keywords = clean_delimited_list(search_string)
    found = search_engine.search(keywords)
    if found:
        search_engine.manage_shortcut_folder(keywords, found)
