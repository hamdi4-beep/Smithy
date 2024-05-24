import random

from lib.tools.standard import *

# Initialize the brains and dice outside of the class to persist state across commands
friendsters = [friendster for friendster in
               FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
random.shuffle(friendsters)
# Dasha-AMVS
if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    try:
        for friendster in friendsters:
            print("you're speaking with:", friendster.name)
            user_input = input("You: ")
            while user_input.lower() != 'next':
                try:
                    friendster.listen(user_input)
                    friendster_text = friendster.talk()

                    print(f'{friendster.brain.xp}|{friendster.name}:', friendster_text)
                    # print('saving...')
                    friendster.save()
                    user_input = input("You: ")
                except ValueError:
                    # Corrupted psi-banana
                    print(f'{friendster.name} is irreparably damaged, deleting')
                    os.remove(os.path.join(relative_project_temp_path(), 'brains', f'{friendster.name}.pkl'))
                    break
    except KeyboardInterrupt:
        print('Exiting gracefully...')
        try:
            friendster.save()
        except NameError:
            print("No Friendster to save")
        print("Goodbye!")
