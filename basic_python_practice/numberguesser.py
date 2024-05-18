import random

def pick_a_number():
    random_number = random.randint(0,100)
    return random_number

def check_numbers(random_number: int, user_input: int):
    if random_number == user_input:
        print("We guessed the same number")
    else:
        print(f"Sorry, the number I was thinking of is {random_number}")

def main():
    correct_guesses = 0
    incorrect_guesses = 0
    user_input = ""

    while user_input != "exit":
        random_number = pick_a_number()
        print("Pick a number from 0 to 100 (or type 'exit' to quit):")
        user_input = input()

        if user_input.lower() == 'exit':
            print("Exiting the program...")
            break

        try:
            user_input = int(user_input)  # Convert to integer
            if check_numbers(random_number, user_input):
                correct_guesses += 1
                print("Correct! Total correct guesses:", correct_guesses)
                print("Total incorrect guesses:", incorrect_guesses)
            else:
                incorrect_guesses += 1
                print("Incorrect! Total correct guesses:", correct_guesses)
                print("Total incorrect guesses:", incorrect_guesses)
        except ValueError:
            print("Please enter a valid number or 'exit'.")

    print(f"Final total correct guesses: {correct_guesses}")
    print(f"Final total incorrect guesses: {incorrect_guesses}")

if __name__ == "__main__":
    main()
