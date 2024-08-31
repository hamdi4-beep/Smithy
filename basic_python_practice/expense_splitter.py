def is_valid_positive_integer(input_str: str) -> bool:
    for char in input_str:
        if not char.isdigit():
            return False
        else:
            return input_str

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

def split_by_percentages(cost:float, num_ppl:int, percentages: list):
    while True:
        try:
            if len(percentages) != num_ppl:
                print("Error: Number of percentages does not match the number of people.")
                return

            total_percentage = sum(percentages)
            if total_percentage != 100:
                print("Error: Total percentage should be 100.")
                for i in range(num_ppl):
                    while True:
                        try:
                            percentage = float(input(f"Enter the percentage for each person {i + 1}: "))
                            if not 0 <= percentage <= 100:
                                raise ValueError("Percentage must be between 0 and 100.")
                            percentages[i] = percentage
                            break
                        except ValueError as e:
                            print(f"Error: Please enter a valid percentage")
            else:
                shares = [cost * (percentage / 100) for percentage in percentages]
                for i, share in enumerate(shares):
                    print(f"Person {i + 1} pays: ${share:.2f}")
                break
        except ValueError as e:
            print(f"Error: Please input a valid number")
def arbitrary_cost_split(total_cost: float, num_people: int, contributions: list):
    while True:
        try:
            # Convert contributions to floats if they are not None
            for i, contribution in enumerate(contributions):
                if contribution is not None:
                    contributions[i] = float(contribution)

            # Calculate the sum of specified contributions
            specified_sum = sum(c for c in contributions if c is not None)

            # Raise an error if the total contributions exceed the total cost
            if specified_sum > total_cost:
                raise ValueError("Total contributions exceed the total cost.")

            # Calculate the remaining amount to be distributed
            remaining_amount = total_cost - specified_sum

            # Determine the number of people who haven't specified a contribution
            num_remaining_people = num_people - len([c for c in contributions if c is not None])

            # Calculate the share for each person who hasn't specified a contribution
            if num_remaining_people > 0:
                share = remaining_amount / num_remaining_people
            else:
                share = 0

            # Distribute the remaining amount evenly among those who haven't specified a contribution
            shares = [contribution if contribution is not None else share for contribution in contributions]

            # Display the result
            for i, share in enumerate(shares):
                print(f"Person {i+1} pays: ${share:.2f}")
            break
        except ValueError as e:
            print(f"Error: Please enter a valid number")
            print("Please enter valid contributions.")
            for i in range(num_people):
                while True:
                    contribution = input(f"Enter contribution for person {i + 1} (or leave blank if none): ")
                    if contribution == "":
                        contributions[i] = None
                        break
                    else:
                        try:
                            contribution_float = float(contribution)
                            if contribution_float < 0:
                                raise ValueError("Contribution cannot be negative.")
                            contributions[i] = contribution_float
                            break
                        except ValueError as e:
                            print(f"Error:")
                            print("Please enter valid contributions.")

def prompt_and_split():
    while True:
        split_type = input("How would you like to split the cost? Evenly, by percentage, or specially? ")

        if split_type.lower() == "evenly":
            split_evenly()

            while True:
                try:
                    numppl = int(input("Please input how many people are sharing the cost: "))
                    if numppl <= 0:
                        raise ValueError("Number of people cannot be zero or negative.")
                    break
                except ValueError as e:
                    print(f"Error: {e}")

            split_evenly(cost, numppl)
            break

        elif split_type.lower() == "percentage":
            while True:
                try:
                    cost = float(input("Please input the total cost: "))
                    if cost <= 0:
                        raise ValueError("Total cost cannot be zero or negative.")
                    break
                except ValueError as e:
                    print(f"Error: {e}")

            while True:
                try:
                    num_ppl = int(input("Please input how many people are sharing the cost: "))
                    if num_ppl <= 0:
                        raise ValueError("Number of people cannot be zero or negative.")
                    break
                except ValueError as e:
                    print(f"Error: Please enter a valid number")

            percentages = []
            for i in range(num_ppl):
                while True:
                    try:
                        percentage = float(input(f"Enter the percentage for each person {i + 1}: "))
                        if not 0 <= percentage <= 100:
                            raise ValueError("Percentage must be between 0 and 100.")
                        percentages.append(percentage)
                        break
                    except ValueError as e:
                        print(f"Error: Please enter a valid number")

            split_by_percentages(cost, num_ppl, percentages)
            break

        elif split_type.lower() == "specially":
            while True:
                try:
                    total_cost = float(input("Please input the total cost: "))
                    if total_cost <= 0:
                        raise ValueError("Total cost cannot be zero or negative.")
                    break
                except ValueError as e:
                    print(f"Error: Please enter a valid number")

            while True:
                try:
                    num_people = int(input("Enter the number of people: "))
                    if num_people <= 0:
                        raise ValueError("Number of people cannot be zero or negative.")
                    break
                except ValueError as e:
                    print(f"Error: Please input a valid number")

            contributions = []
            for i in range(num_people):
                while True:
                    contribution = input(f"Enter contribution for person {i + 1} (or leave blank if none): ")
                    if contribution == "":
                        contributions.append(None)
                        break
                    else:
                        try:
                            contribution_float = float(contribution)
                            if contribution_float < 0:
                                raise ValueError("Contribution cannot be negative.")
                            contributions.append(contribution_float)
                            break
                        except ValueError as e:
                            print(f"Error: Please enter a valid number")

            arbitrary_cost_split(total_cost, num_people, contributions)
            break

        else:
            print("Please input a valid option (evenly, percentage, or specially).")

# Call the function
prompt_and_split()
