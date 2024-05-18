def is_valid_positive_integer(input_str: str) -> bool:
    for char in input_str:
        if not char.isdigit():
            return False
        else:
            return input_str

#result = is_valid_positive_integer("10")
#print(result)

def split_evenly():
    while True:
        try:
            cost = float(input("Please input the cost of the item: "))
            numppl_input = input("Please input how many people are sharing the cost: ")
            if is_valid_positive_integer(numppl_input) == False:
                print("Error: Please enter a valid positive integer for the number of people.")
            elif not numppl_input:
                print("Error: Please enter a valid positive integer for the number of people.")
            else:
                numppl = int(numppl_input)
                if numppl <= 0:
                    print("Error: Number of people cannot be zero or negative.")
                else:
                    split_cost = cost / numppl
                    print(f'The cost split evenly between everyone is {split_cost}')
                    break
        except ValueError:
            print("Error: Please enter a valid number for the cost.")

#split_evenly()

def get_contributions(numppl: int):
    contributions = []
    for i in range(numppl):
        while True:
            contribution = input(f"Enter contribution for person {i + 1} (or leave blank if none): ")
            if contribution == "":
                contributions.append(None)
                break
            try:
                contributions.append(float(contribution))
                break
            except ValueError:
                print("Error: Please enter a valid number.")
    return contributions

def get_numppl():
    while True:
        numppl_input = input("How many people will be splitting the cost? ")
        try:
            num_ppl = int(numppl_input)
            if num_ppl <= 0:
                raise ValueError("Number of people must be greater than 0.")
            return num_ppl
        except ValueError as e:
            print(f"Error: {e}")

def get_total_cost():
    while True:
        total_cost_input = input("Please enter the total cost: ")
        try:
            total_cost = float(total_cost_input)
            if total_cost <=0:
                raise ValueError("Total cost must be greater than 0.")
            return total_cost
        except ValueError as e:
            print(f"Error: {e}")

## that failed as expected
def get_percentages(num_ppl: int):
    percentages = []
    for i in range(num_ppl):
        while True:
            percentage_input = float(input(f"Enter the percentage for person {i+1}: "))
            try:
                percentage = float(percentage_input)
                if not (0 <= percentage <= 100):
                    raise ValueError("Percentage must be between 0 and 100")
                percentages.append(percentage)
                break
            except ValueError as e:
                print(f"Error: {e}")
    return percentages

#trying again:
def get_percentagesV3(num_ppl: int):
    while True:
        percentages = []
        total_percentage = 0
        for i in range (num_ppl):
            while True:
                try:
                    percentage_input = float(input(f"Enter the percentage for person {i+1}: "))
                    if not (0 <= percentage_input <= 100):
                        raise ValueError("Percentage must be between 0 and 100.")
                    total_percentage += percentage_input
                    percentages.append(percentage_input)
                    break
                except ValueError:
                    print("Error: Please enter a valid percentage between 0 and 100.")
        if total_percentage != 100:
            print("Error: The total percentage should be exactly 100. Please re-enter all percentages.")
        else:
            return percentages

#this version works

def get_total_cost():
    while True:
        total_cost_input = input("Please enter the total cost: ")
        try:
            total_cost = float(total_cost_input)
            if total_cost <=0:
                raise ValueError("Total cost must be greater than 0.")
            return total_cost
        except ValueError:
            print("Error: Please enter a valid dollar amount.")

# works get_total_cost()

def get_numppl():
    while True:
        numppl_input = input("How many people will be splitting the cost? ")
        try:
            num_ppl = int(numppl_input)
            if num_ppl <= 0:
                raise ValueError("Number of people must be greater than 0.")
            return num_ppl
        except ValueError:
            print("Error: Please enter a valid whole number for the number of people.")

# works get_numppl()



get_contributions(56.13, 4)