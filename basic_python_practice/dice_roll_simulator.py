from lib.tools.standard import *
import typer
import re

app = typer.Typer()
class Dice:
    def __init__(self, sides):
        self.sides = sides

    def roll(self):
        return chaos_helper.randint(1, self.sides)

# Subclasses for different types of dice

class D4(Dice):
    def __init__(self):
        super().__init__(4)

class D6(Dice):
    def __init__(self):
        super().__init__(6)

class D8(Dice):
    def __init__(self):
        super().__init__(8)

class D10(Dice):
    def __init__(self):
        super().__init__(10)

class D12(Dice):
    def __init__(self):
        super().__init__(12)

class D20(Dice):
    def __init__(self):
        super().__init__(20)

# Example usage
def roll_dice(dice_string):
    rolls = []
    dice_specs = re.findall(r'(\d+)d(\d+)', dice_string)
    for num, sides in dice_specs:
        num = int(num)
        sides = int(sides)
        for _ in range(num):
            dice = Dice(sides)
            rolls.append(dice.roll())
    return rolls

@app.command()
def roll(dice_string: str = "", sum_results: bool = False):
    """
    Roll the specified dice.

    Args:
        dice_string (str): The dice specification (e.g., '2d6 1d20'). Defaults to an empty string.
        sum_results (bool): Whether to sum the results or not. Defaults to False.
    """
    if not dice_string:
        typer.echo("Please provide a dice string.")
        raise typer.Exit(code=1)

    rolls = roll_dice(dice_string)
    if sum_results:
        total = sum(rolls)
        typer.echo(f"Rolling {dice_string}: Total = {total}")
    else:
        typer.echo(f"Rolling {dice_string}: {rolls}")

if __name__ == "__main__":
    typer.run(roll)