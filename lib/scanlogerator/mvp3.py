import lib.vaultinator.vault_finder
from lib.scanlogerator.objects.scanlog import ScanLog
from lib.tools.cli import dprint

if __name__ == "__main__":
    scan_dir = '../../../../'
    vaults = lib.vaultinator.vault_finder.VaultFinder(scan_dir)
    for vault in vaults:
        dprint(vault)
    scan_log = ScanLog()
