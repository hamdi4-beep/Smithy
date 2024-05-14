from lib.kaizen.decorators.kaizenify import kaizenify
from lib.tools.cli import dprint
from lib.vaultinator.local_folder import LocalFolder


class VaultFinder:
    @kaizenify
    def __init__(self, root_dir: str, minimum_md_files=5, ignore_hidden=True, ignored_directories=[]):
        """
        Find all vaults that are children of a root image_directory
        :param root_dir:
        :param minimum_md_files:
        """
        self.root_dir = root_dir
        self.root_folder = LocalFolder(self.root_dir)
        self.minimum_md_files = minimum_md_files
        self.ignored_directories = set(ignored_directories)
        self.ignore_hidden = ignore_hidden

    def __iter__(self):
        return self._find_vaults()

    @kaizenify
    def _folder_is_vault(self, folder: LocalFolder):
        if '.' in folder.name and self.ignore_hidden:
            # This is a hidden folder
            return False
        for ignored_folder in self.ignored_directories:
            if ignored_folder in folder.path:
                return False
        is_git_repository = '.git' in folder.folders
        is_obsidian_vault = '.obsidian' in folder.folders
        has_a_lot_of_md_files = sum(['.md' in filename for filename in folder.files]) > self.minimum_md_files
        if is_git_repository or is_obsidian_vault:
            return True
        elif has_a_lot_of_md_files:
            dprint(
                f"We're pretty sure {folder.path} is a vault because it has more than {self.minimum_md_files} md-files")
        else:
            return False

    @kaizenify
    def _find_vaults(self):
        for dirpath, dirnames, filenames in self.root_folder.walk:
            is_vault = self._folder_is_vault(LocalFolder(dirpath))
            if is_vault:
                yield dirpath
