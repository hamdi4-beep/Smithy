import random

from lib.tools.standard import *

# Initialize the friendsters
friendsters = [friendster for friendster in
               FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
random.shuffle(friendsters)


def process_markdown_files(directory: str):
    try:
        for friendster in friendsters:
            for root, dirs, files in os.walk(directory):
                for index, file in tqdm(enumerate(files)):
                    if file.endswith(".md"):
                        path = os.path.join(root, file)
                        with open(path, 'r', encoding='utf-8') as f:
                            text = f.read()
                        # Process the text with each Friendster
                        friendster.listen(text)
            friendster.save()
    except KeyboardInterrupt:
        print('Exiting gracefully...')
        for friendster in friendsters:
            friendster.save()
        print("Goodbye!")


if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    directory = "../../Obsidian"
    process_markdown_files(directory)
