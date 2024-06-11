from lib.aery.friendsters.friendster import Friendster
from lib.tools.standard import *

# Initialize the brains and dice outside of the class to persist state across commands
brains = [brain for brain in BrainVendor(make_path_exist(relative_project_temp_path(), 'brains'))]
hammer_name = 'Addia-kXWO'
anvil_name = 'Minny-NYNG'

hammer_brain, anvil_brain = [brain for brain in brains if brain.name in {hammer_name, anvil_name}]

hammer = Friendster(hammer_brain)
anvil = Friendster(anvil_brain)
# Dasha-AMVS
if __name__ == '__main__':
    user_input = input("You: ")
    try:
        while True:
            hammer.listen(user_input)
            anvil.listen(user_input)
            print(f'{hammer.name}:', hammer.talk(52))
            print(f'{anvil.name}:', anvil.talk(52))
            user_input = input("You: ")
            print('saving...')
            anvil.save()
            hammer.save()
    except KeyboardInterrupt:
        print("Goodbye!")
