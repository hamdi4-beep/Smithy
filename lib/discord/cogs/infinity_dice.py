from discord.ext import commands

from lib.tools.standard import *
from lib.very_large_dice.vld import PossessedDice

# Initialize the brains and dice outside of the class to persist state across commands
brains = [brain for brain in BrainVendor(make_path_exist(relative_project_temp_path(), 'brains'))]
hammer_name = 'Vivian-SGND'
anvil_name = 'Sibby-tRRU'

hammer_brain, anvil_brain = [brain for brain in brains if brain.name in {hammer_name, anvil_name}]
hammer_dice = PossessedDice(hammer_brain, 1024)
anvil_dice = PossessedDice(anvil_brain, 1024)
roll_tracker = {
    'hammer': [],
    'anvil': []
}


class PossessedDiceCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_connect(self):
        print("Connected, logging in")

    @commands.Cog.listener()
    async def on_ready(self):
        print(f'Logged in as {self.bot.user.name}')

    @commands.command()
    async def roll_hammer(self, ctx):
        result = self.roll('hammer')
        await ctx.reply(f"Hammer roll: {result.value} at {result.timestamp}")

    @commands.command()
    async def roll_anvil(self, ctx):
        result = self.roll('anvil')
        await ctx.reply(f"Anvil roll: {result.value} at {result.timestamp}")

    @commands.command()
    async def ask_vivian(self, ctx, *, text):
        hammer_brain.read_text(text)
        result = self.roll('anvil')
        await ctx.reply(f"## Vivian:`{result}`")

    @commands.command()
    async def ask_sibby(self, ctx, *, text):
        anvil_brain.read_text(text)
        result = self.roll('anvil')
        await ctx.reply(f"## Sibby:`{result}`")

    @commands.command()
    async def read_to_vivian(self, ctx, *, text):
        hammer_brain.read_text(text)
        await ctx.reply(f"Read to Vivian: {text}")

    @commands.command()
    async def read_to_sibby(self, ctx, *, text):
        anvil_brain.read_text(text)
        await ctx.reply(f"Read to Sibby: {text}")

    def roll(self, hammer_or_anvil: str):
        now = datetime.datetime.now().isoformat()
        dice = hammer_dice if 'hammer' in hammer_or_anvil else anvil_dice
        roll_result = dice.roll()
        roll_tracker[hammer_or_anvil].append((roll_result, now))
        return roll_result


async def setup(bot):
    await bot.add_cog(PossessedDiceCog(bot))
