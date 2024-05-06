from lib.tools.cli import dprint
from lib.tools.file_tools.files import find_large_files, change_to_project_root

if __name__ == '__main__':
    change_to_project_root()
    dprint(find_large_files('.', 5), pprinted=True)
