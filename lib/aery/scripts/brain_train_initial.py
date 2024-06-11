from lib.aery.friendsters.friendster import Friendster
from lib.tools.standard import *

# Initialize the brains and dice outside of the class to persist state across commands
brains = [brain for brain in BrainVendor(make_path_exist(relative_project_temp_path(), 'brains'))]
friendsters = [Friendster(brain) for brain in brains]
# Dasha-AMVS
if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    with open('var/10k-english.txt', 'r') as f:
        lines = f.readlines()
    ten_k_english = ' '.join(lines)
    try:
        for friendster in friendsters:
            try:
                friendster.listen(ten_k_english)
                friendster_text = friendster.talk()

                print(f'{friendster.name}:', friendster_text)
                print('saving...')
                friendster.save()
            except ValueError:
                # Corrupted psi-banana
                print(f'{friendster.name} is irreparably damaged, deleting')
                os.remove(os.path.join(relative_project_temp_path(), 'brains', f'{friendster.name}.pkl'))
    except KeyboardInterrupt:
        print('Exiting gracefully...')
        try:
            friendster.save()
        except NameError:
            print("No Friendster to save")
        print("Goodbye!")
