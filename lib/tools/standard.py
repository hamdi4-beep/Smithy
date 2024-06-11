"""
Creates an extended default namespace, so we don't always have to be importing our
utility functions
"""
try:
    import dill
    import seaborn
    from tqdm import tqdm
    from lib.aery.brainiac.factory import BrainFactory
    from lib.aery.brainiac.vendor import BrainVendor
    from lib.aery.friendsters.friendster_vendor import FriendsterVendor
    from lib.kaizen.decorators.kaizenify import kaizenify
    from lib.tools.cli import dprint
    from lib.tools.file_tools.files import (change_to_project_root,
                                            quickwrite, quickload, find_project_root,
                                            make_path_exist, dump_json,
                                            relative_project_temp_path,
                                            relative_project_env_path)
    from collections import defaultdict, namedtuple, OrderedDict, Counter
    import os
    import functools
    import numpy as np
    import string
    import time
    from matplotlib import pyplot as plt
    from dotenv import load_dotenv
    import datetime
    from rich import print as rprint

    not_isoformat = "%Y-%m-%dT%H.%M.%S.ms%f"
    seaborn.set_theme(context='poster', style='darkgrid')
    chaos = BrainFactory(number_of_brains=1)[0]
    absolute_project_root = find_project_root(absolute=True)
    brains_dir = os.path.join(absolute_project_root, 'tmp', 'brains')
    if os.path.exists(brains_dir):
        brain_id = chaos.choice(os.listdir(brains_dir))
        brain_filepath = os.path.join(brains_dir, brain_id)
        dprint(f"Hi, I'm {brain_id[:-4]}, here for all your randomness needs!")
        project_tmp_dir = os.path.join(absolute_project_root, 'tmp')
        with open(brain_filepath, 'rb') as f:
            chaos_helper = dill.load(f)
    else:
        print(f"Hi, I'm Chaos, I'm new!")
        chaos_helper = chaos
    dotenv_path = os.path.join(relative_project_env_path(), '.env-dev')
    load_dotenv(dotenv_path)
except Exception as e:
    print(e)
    print("Something went wrong trying to load the extended standard library")
