import os

from lib.tools.file_tools.files import find_project_root

absolute_project_root = find_project_root(absolute=True)
brains_dir = os.path.join(absolute_project_root, 'tmp', 'brains')
