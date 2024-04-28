import os
from functools import lru_cache

from lib.kaizen.decorators.main import kaizenify


class LocalFolder:
    @kaizenify
    def __init__(self, path: str):
        self.path = path
        self.walk = os.walk(path)

    @kaizenify
    @lru_cache
    def ls(self, list_all=False):
        """
        ls = list
        :return: (directories, files)
        """
        directories = []
        files = []
        items_list = os.listdir()
        if list_all:
            return items_list

        for item in items_list:
            if os.path.isdir(item):
                directories.append(item)
            else:
                files.append(item)
        return directories, files

    @property
    def folders(self):
        return self.ls()[0]

    @property
    def files(self):
        return self.ls()[1]
