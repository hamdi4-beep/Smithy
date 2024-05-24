import random
import shutil

from lib.tools.standard import *

if __name__ == '__main__':
    directory_path = make_path_exist(relative_project_temp_path(), 'brains')
    brain_files = [x for x in os.listdir(directory_path) if x.endswith('.pkl')]
    random.shuffle(brain_files)
    for filename in brain_files[:-12]:
        full_path = os.path.join(directory_path, filename)
        dest_path = os.path.join(directory_path, 'archive', filename)
        if os.path.exists(dest_path):
            os.remove(dest_path)
        shutil.move(full_path, os.path.join(directory_path, 'archive'))
