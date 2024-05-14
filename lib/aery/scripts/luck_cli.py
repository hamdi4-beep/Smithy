from lib.tools.standard import *

again = 'y'
while again.lower() != 'n':
    question = input("I can give you odds on anything, what would you like odds for?: ")
    info = input("Is there anything I should know?: ")
    times = int(input("How many times would you like me to think (This does change your results): "))
    print("Thinking...")
    for i in tqdm(range(times * 50)):
        chaos_helper.read_text(f'Question: {question}\nContext: {info}')
    print(f'Your odds are: {round(chaos_helper.so_random(), 4) * 100}%')
    again = input("Would you like to play again? (y/n): ")
