from lib.tools.standard import *

question = input("I can give you odds on anything, what would you like odds for?: ")
times = int(input("How many times would you like me to think (This does change your results): "))
print("Thinking...")
for i in range(times * 50):
    chaos_helper.read_text(question)
print(f'Your odds are: {round(chaos_helper.so_random(), 4) * 100}%')
