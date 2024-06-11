import os

import dill


class FriendsterVendor:
    def __init__(self, brains_dir):
        self.friendsters_dir = brains_dir
        self.brains = self._load_friendsters()

    def __len__(self):
        return len(self.brains)

    def _load_friendsters(self):
        friendsters = []
        if not os.path.exists(self.friendsters_dir):
            print('No friendsters found')
            return friendsters
        for file in os.listdir(self.friendsters_dir):
            filepath = os.path.join(self.friendsters_dir, file)
            if os.path.isdir(filepath):
                continue
            with open(filepath, 'rb') as f:
                try:
                    friendsters.append(dill.load(f))
                except Exception as e:
                    RuntimeWarning(f"Couldn't load dill file: {filepath}")
        return friendsters

    def get_friendster(self, index):
        if index < 0 or index >= len(self.brains):
            raise IndexError("Friendster index out of range")
        return self.brains[index]

    def __getitem__(self, index):
        return self.get_friendster(index)
