import os

from lib.tools.cli import dump_json


def change_to_project_root():
    current_dir = os.getcwd()  # Get the current working directory
    while current_dir != os.path.dirname(current_dir):  # Check if we are at the root
        if ".git" in os.listdir(current_dir):  # Check if .git directory is in the current directory
            os.chdir(current_dir)  # Change to this directory if .git is found
            print(f"Changed working directory to project root: {current_dir}")
            return
        current_dir = os.path.dirname(current_dir)  # Move up to the parent directory
    print("No .git directory found in any parent directories.")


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

    if os.path.splitext(filename)[-1] == '.json':
        dump_json(data, fp=filepath)
    else:
        with open(filepath, 'w' if not append else 'a') as file:
            file.write(data)



