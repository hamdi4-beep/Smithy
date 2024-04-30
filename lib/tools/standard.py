"""
Creates an extended default namespace so we don't always have to be importing our
utility functions
"""
try:
    import dill
    import seaborn
    from tqdm import tqdm
    from lib.aery.aerys import Aerys
    from lib.aery.brainiac.factory import BrainFactory
    from lib.kaizen.decorators.kaizenify import kaizenify
    from lib.tools.cli import dprint
    from lib.tools.files import change_to_project_root, quickwrite, find_project_root
    from collections import defaultdict, namedtuple, OrderedDict, Counter
    import os
    import functools
    import numpy as np
    import string
    seaborn.set_style('darkgrid')
    seaborn.set_theme('dark')
    aerys = Aerys()
    chaos = BrainFactory(number_of_brains=1)[0]
    absolute_project_root = find_project_root(absolute=True)
    brains_dir = os.path.join(absolute_project_root, 'tmp', 'brains')
    brain_id = chaos.choice(os.listdir(brains_dir))
    brain_filepath = os.path.join(brains_dir, brain_id)
    dprint(f"Hi, I'm {brain_id[:-4]}, here for all your randomness needs!")
    project_tmp_dir = os.path.join(absolute_project_root, 'tmp')
    with open(brain_filepath, 'rb') as f:
        chaos_helper = dill.load(f)
except Exception as e:
    print(e)
    print("Something went wrong trying to load the extended standard library")