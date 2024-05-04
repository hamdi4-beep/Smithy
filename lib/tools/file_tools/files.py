import os
import pickle

import dill

from lib.tools.cli import dump_json, dprint


def find_project_root(absolute=False):
    current_dir = os.getcwd()  # Get the current working directory
    start_dir = current_dir
    while current_dir != os.path.dirname(current_dir):  # Check if we are at the root
        if ".git" in os.listdir(current_dir):  # Check if .git directory is in the current directory
            # dprint(f"Project root found: {current_dir}")
            if not absolute:
                return os.path.relpath(current_dir, start_dir)
            else:
                return current_dir
        current_dir = os.path.dirname(current_dir)  # Move up to the parent directory
    dprint("No .git directory found in any parent directories.")
    return None


def change_to_project_root():
    os.chdir(find_project_root())


def upsert_path(directory_path):
    if os.path.isfile(directory_path):
        raise ValueError(f"file {directory_path} exists and is not a directory")
    elif not os.path.isdir(directory_path):
        os.makedirs(directory_path)
    return directory_path


def quickwrite(data, filename, extension=None, directory_path='tmp', append=False):
    filename = filename if extension is None else f"{filename}.{extension}"

    if not os.path.exists(directory_path):
        upsert_path(directory_path)
    filepath = os.path.join(directory_path, filename)
    file_extension = os.path.splitext(filename)[-1]
    if file_extension == '.json':
        dump_json(data, path=directory_path, filename=filename)
    elif file_extension == '.pkl':
        with open(filepath, 'wb') as f:  # Overwrites any existing file.
            dill.dump(data, f, pickle.HIGHEST_PROTOCOL)
    else:
        with open(filepath, 'w' if not append else 'a') as file:
            file.write(data)


def find_large_files(path='.', num_megabytes=1):
    # 1MB == 1 * 1024 * 1024 bytes
    size_threshold = num_megabytes * 1024 * 1024
    large_files = []
    for foldername, subfolders, filenames in os.walk(path):
        for filename in filenames:
            file_path = os.path.join(foldername, filename)
            file_size = os.path.getsize(file_path)
            if file_size > size_threshold:
                large_files.append(file_path)
    return large_files


def make_path_exist(*path_parts):
    filename = None
    # If the last part of path contains a '.', it might be a file
    path = os.path.join(*path_parts)
    path_parts = os.path.split(path)
    if '.' in path_parts[-1]:
        # This might be a file
        path_parts = path_parts[:-1]
    upsert_path(os.path.join(*path_parts))
    return path


def relative_project_temp_path():
    return make_path_exist(find_project_root(absolute=False), 'tmp')


def relative_project_env_path():
    return make_path_exist(find_project_root(absolute=False), 'env')
