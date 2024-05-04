import json
import os

from PIL import Image
from win32com.client import Dispatch


def create_shortcut(destination, target_file):
    """
    Create a windows shortcut
    :param destination: Where the shortcut is created
    :param target_file: Where the shortcut points to
    :return:
    """

    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(destination)
    shortcut.Targetpath = target_file
    shortcut.save()


def get_shortcut_target(shortcut_path):
    shell = Dispatch("WScript.Shell")
    shortcut = shell.CreateShortCut(shortcut_path)
    return shortcut.Targetpath


def dump_json(an_object, name, location='var'):
    if not name.endswith('.json'):
        name = f'{name}.json'
    filepath = os.path.join(location, name)
    with open(filepath, 'w') as f:
        json.dump(an_object, f, indent=2)


def prompt_formatter(disgusting_prompt):
    return disgusting_prompt.replace("'", "")


def extract_invoke_data(invoke_metadata_dict):
    return_dict = {
        "mode": invoke_metadata_dict['generation_mode'],
        "positive_prompt": prompt_formatter(invoke_metadata_dict['positive_prompt']),
        "negative_prompt": prompt_formatter(invoke_metadata_dict['negative_prompt']),
    }
    if 'loras' in invoke_metadata_dict:
        return_dict['loras'] = invoke_metadata_dict['loras']

    return return_dict


def get_image_metadata(filepath):
    """
    Get EXIF metadata from an image file
    :param filepath:

    :return:
    """
    im = Image.open(filepath)
    im.load()  # Needed only for .png EXIF data (see citation above)
    return im.info


def get_invoke_metadata(filepath):
    filename = os.path.split(filepath)[-1]
    if 'png' not in filename:
        return False
    metadata = get_image_metadata(filepath)
    if 'invokeai_metadata' not in metadata:
        return False
    return json.loads(metadata['invokeai_metadata'])


def clean_delimited_list(some_string, delimiter=","):
    return [x.strip() for x in some_string.split(delimiter)]
