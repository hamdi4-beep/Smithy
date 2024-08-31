def split_evenly(cost_total: float, num_ppl: int):
    even_split = cost_total / num_ppl
    print(f'The cost split evenly between everyone is {even_split}')

def split_by_percentage(cost_total: float, percentages: list):
    shares = [cost_total * (percentage / 100) for percentage in percentages]
    for i, share in enumerate(shares):
        print(f"Person {i+1} pays: ${share:.2f}")

def split_arbitrarily(cost_total: float, contributions: list):
    specified_sum = sum(c for c in contributions if c is not None)
    remaining_amount = cost_total - specified_sum
    num_remaining_ppl = len(contributions) - len([c for c in contributions if c is not None])

    if num_remaining_ppl > 0:
        share = remaining_amount/num_remaining_ppl
    else:
        share = 0

    shares = [contribution if contribution is not None else share for contribution in contributions]

    for i, share in enumerate(shares):
        print(f"Person {i+1} pays: ${share: .2f}")

def get_contributions(total_cost: float, numppl: int):
    contributions = []
    for i in range(numppl):
        while True:
            contribution = input(f"Enter contribution for person {i + 1} (or leave blank if none): ")
            if contribution == "":
                contributions.append(None)
                break
            try:
                contribution_float = float(contribution)
                if contribution_float < 0:
                    print("Error: Contributions cannot be negative.")
                else:
                    contributions.append(contribution_float)
                    break
            except ValueError:
                print("Error: Please enter a valid contribution amount.")
    total_contributions = sum(c for c in contributions if c is not None)
    if total_contributions > total_cost:
        print("Error: Total contributions exceed the total cost. Please adjust the contributions.")
        return get_contributions(total_cost, numppl)
    return contributions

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

def get_percentages(num_ppl: int):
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

def decide_split_type():
    split_type = input("How would you like to split the cost? Evenly, by Percentage or Arbitrarily? ")
    if split_type.lower() == "evenly":
        total_cost = get_total_cost()
        numppl = get_numppl()
        split_evenly(total_cost, numppl)
    elif split_type.lower() == "percentage":
        total_cost = get_total_cost()
        numppl = get_numppl()
        percentage_list = get_percentages(numppl)
        split_by_percentage(total_cost,percentage_list)
    elif split_type.lower() == "arbitrarily":
        total_cost = get_total_cost()
        numppl = get_numppl()
        contributions_list = get_contributions(total_cost, numppl)
        split_arbitrarily(total_cost,contributions_list)
    else:
        print("Invalid input. Please select evenly, percentage or arbitrarily.")
        return decide_split_type()

decide_split_type()