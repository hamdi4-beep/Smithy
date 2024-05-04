from lib.chatgpt.chat_client import ChatGPTConversation
from lib.tools.standard import *

if __name__ == '__main__':
    harmed_conversation_path = os.path.join(find_project_root(absolute=False), 'var')
    harmed_filepath = os.path.join(harmed_conversation_path, 'HARM.md')
    descriptions = defaultdict(list)
    letters = defaultdict(list)

    with open(harmed_filepath, 'r') as f:
        content = f.read()

    lines = content.split('\n')
    lines = [line for line in lines if line.startswith('- **')]

    conversation = ChatGPTConversation()
    conversation.system_prompt = f"""What follows is a large block of text,it is your task to \
                                    improve its readability by making compliant with a consistent
                                    standard. You will be given a few lines at a time. Do not
                                    attempt to respond to all of it at once
                                    
                                    Here is the contents of HARM.md:
                                    ```md
                                    {content}
                                    ```"""

    for chunk in lines[::3]:
        chunk = '\n'.join(chunk)

        prompt = f"""\
        Here are the lines you are to operate on:
        {chunk}
            
        This is what we want each line of the output to look like
        ```
        W = Well-being (Scale of 1-10, where 10 is significant disruption to overall well-being)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        W = NewWord (New Description)
        ```
        The equals sign and parentheses are important do not put ** characters in. Replace NewWord with new words
        that start with the character, and write an appropriate description
        
        Your reply MUST be in exactly this format, including the backticks. Any less or any more will cause
        parse errors
        
        Each line MUST contain 
        1. A letter
        2. An equals sign
        3. A word or phrase that starts with the letter
        4. Parentheses
        5. Inside the parentheses, what scale the thing is measured on
        6. Also inside the parentheses, more words describing the word
        
        """
        response = conversation.say(prompt)
        quickwrite(response, filename='HARM.txt', append=True,
                   directory_path=relative_project_temp_path())

        time.sleep(chaos_helper.so_random() * 10)
