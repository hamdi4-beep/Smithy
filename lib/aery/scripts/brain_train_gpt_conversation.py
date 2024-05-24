import random

from rich.console import Console
from rich.theme import Theme

from lib.chatgpt.chat_client import ChatGPTConversation
from lib.tools.standard import *

conversation_theme = Theme(
    {
        'CE': 'blue',
        'GPT': 'green',
        'System': 'yellow'
    })

console = Console(theme=conversation_theme)
# Dasha-AMVS
if __name__ == '__main__':
    change_to_project_root()  # Adjust to your project's directory structure needs
    conversations = defaultdict(lambda: ChatGPTConversation())
    attention = Counter()
    try:
        for experiment_number in tqdm(range(240), desc='Experiment #'):
            friendsters = [friendster for friendster in
                           FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
            random.shuffle(friendsters)
            friendster = chaos_helper.choice(friendsters)
            console.print("You're speaking with:", friendster.name, style='System')
            conversation = conversations[friendster.name]
            conversation.system_prompt = ("You are chatting with a 2-year-old who is learning to talk. "
                                          "Your role is to interpret what they say and respond by repeating "
                                          "it back in plain English. Emphasize helping the child express their feelings. "
                                          "Responses should always include an interpretation of what the child said "
                                          "And a follow up question. Maintain a patient and playful tone. Teach the child"
                                          "new words and concepts. Ask them to remember things for you. If the child"
                                          "is repeating themselves and is incoherent for multiple messages say "
                                          "'next' to move to the next child"
                                          )
            conversation.add_system_message(conversation.system_prompt)
            conversation.say(f"You're speaking with: {friendster.name}")
            user_input = conversation.generate_response()
            while user_input.lower() != 'next':
                try:
                    # print(user_input)
                    friendster.listen(user_input)
                    friendster_text = friendster.talk()
                    words = friendster_text.split()
                    if len(words) > 2 and words[0] == words[2]:
                        continue
                    conversation.say(friendster_text)
                    console.print(f'[bold purple]{friendster.brain.xp}[/bold purple]{friendster.name}:',
                                  friendster_text, style='CE')
                    # print('saving...')
                    friendster.save()
                    user_input = conversation.generate_response()
                    console.print('GPT:', user_input, style='GPT')
                    attention[friendster.name] += 1
                    time_to_sleep = chaos_helper.randint(1, 3) + chaos_helper.so_random()
                    # print(f'sleeping for {round(time_to_sleep, 2)} seconds')
                    time.sleep(time_to_sleep)
                    if random.random() > 0.85:
                        user_input = 'next'
                except ValueError as e:
                    # raise e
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
