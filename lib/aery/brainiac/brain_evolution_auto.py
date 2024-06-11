from lib.aery.friendsters.friendster import Friendster
from lib.tools.standard import *

# Initialize the brains and dice outside of the class to persist state across commands
brains = [brain for brain in BrainVendor(make_path_exist(relative_project_temp_path(), 'brains'))]
hammer_name = 'Holly-Anne-CbXc'
anvil_name = 'Wilow-XMDs'

hammer_brain, anvil_brain = [brain for brain in brains if brain.name in {hammer_name, anvil_name}]

hammer = Friendster(hammer_brain)
anvil = Friendster(anvil_brain)
# Dasha-AMVS
if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    directory = "../../Obsidian"
    words = Counter()
    try:
        for root, dirs, files in os.walk(directory):
            for index, file in enumerate(files):
                if file.endswith(".md"):
                    path = os.path.join(root, file)
                    with open(path, 'r', encoding='utf-8') as f:
                        text = f.read()
                    hammer.listen(text)
                    anvil.listen(text)
                    hammer_text = hammer.talk(52)
                    for word in hammer_text.split(' '):
                        words[word] += 1
                    anvil_text = anvil.talk(52)
                    for word in anvil_text.split(' '):
                        words[word] += 1
                    print(f'{hammer.name}:', hammer_text)
                    print(f'{anvil.name}:', anvil_text)
                    print('saving...')
                    anvil.save()
                    hammer.save()
    except KeyboardInterrupt:
        print(words.most_common(25))
        print('Exiting gracefully...')
        anvil.save()
        hammer.save()
        print("Goodbye!")
