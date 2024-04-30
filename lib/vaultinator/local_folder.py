import os

from lib.kaizen.decorators.kaizenify import kaizenify
from lib.tools.cli import dprint


class LocalFolder:
    @kaizenify
    def __init__(self, path: str):
        self.path = path
        self.walk = os.walk(path)
        self.name = os.path.basename(path)

    @kaizenify
    def ls(self, list_all=False):
        """
        ls = list
        :return: (directories, files)
        """
        dprint("Lsting", self.path)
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
