import random

from lib.tools.standard import *


# Initialize the brains and dice outside of the class to persist state across commands


def love_message_map(chaos_number):
    if chaos_number < 5:
        print(f"This love was not to be, they exchanged only {chaos_number} messages")
    elif 5 <= chaos_number < 10:
        print(f"This pair has a spark! They exchanged {chaos_number} moments of affection")
    elif 10 <= chaos_number < 20:
        print(f"It's heating up! They've shared {chaos_number} messages of love")
    elif 20 <= chaos_number < 30:
        print(f"True lovers! They exchanged {chaos_number} memories through messages")
    elif 30 <= chaos_number < 40:
        print(f"Deeper love truly exists, these two exchanged {chaos_number} messages of their hearts")
    elif 40 <= chaos_number < 50:
        print(f"Talk about inseparable, they penned {chaos_number} messages to each other")
    elif 50 <= chaos_number < 60:
        print(f"With {chaos_number} messages, this is a love that's truly enduring")
    elif 60 <= chaos_number < 70:
        print(f"This love knows no bounds! The proof is in the {chaos_number} messages they've shared")
    elif 70 <= chaos_number < 80:
        print(f"Soulmates can be real! {chaos_number} messages are proof of this")
    elif 80 <= chaos_number < 90:
        print(f"This love could move mountains with their {chaos_number} shared messages")
    elif 90 <= chaos_number < 100:
        print(f"A love story never so beautifully written, {chaos_number} messages and counting")
    elif 100 <= chaos_number < 110:
        print(f"This pair's connection is electric! {chaos_number} shared messages can't deny")
    elif 110 <= chaos_number < 118:
        print(f"Unstoppable, irreplaceable, undeniable love captured in {chaos_number} messages")
    else:
        print(f"Beyond love: a unique bond captured through {chaos_number} messages")


# Dasha-AMVS
if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    try:
        for _ in range(10_000):
            friendsters = [friendster for friendster in
                           FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
            random.shuffle(friendsters)
            friendster1 = chaos_helper.choice(friendsters)
            friendster2 = chaos_helper.choice(friendsters)
            print(f'{friendster1.name}:{friendster2.name}')
            chaos_number = chaos_helper.randint(1, 9)
            love_message_map(chaos_number)
            for _ in tqdm(range(chaos_number)):
                try:
                    friendster1.listen(friendster2.talk())
                    friendster2.listen(friendster1.talk())
                    friendster1.save()
                    friendster2.save()
                except (ValueError, IndexError) as e:
                    # raise e
                    # Corrupted psi-banana
                    print(f'{friendster1.name} and {friendster2.name} are irreparably damaged, deleting')
                    filepath1 = os.path.join(relative_project_temp_path(), 'brains', f'{friendster1.name}.pkl')
                    filepath2 = os.path.join(relative_project_temp_path(), 'brains', f'{friendster2.name}.pkl')
                    if os.path.exists(filepath1):
                        os.remove(filepath1)
                    if os.path.exists(filepath2):
                        os.remove(filepath2)
                    break
    except KeyboardInterrupt:
        print('Exiting gracefully...')
        try:
            friendster1.save()
            friendster2.save()
        except NameError:
            print("No Friendster to save")
        print("Goodbye!")
