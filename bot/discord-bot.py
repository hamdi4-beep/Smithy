import discord
from discord.ext import commands
from dotenv import load_dotenv

from lib.tools.standard import *

load_dotenv()  # Load environment variables

# Define intents
intents = discord.Intents.all()


class Infinity(commands.Bot):
    cog_load_order = [
        'lib.discord.cogs.debug_cog',
        'lib.discord.cogs.forum_manager'
    ]
    deactivated_cogs = [
        'lib.discord.cogs.invokeai_cog'
    ]

    async def setup_hook(self):
        # Load your cogs here
        for cog_path in self.cog_load_order:
            await self.load_extension(cog_path)
        # Register the slash commands with the bot
        await self.tree.sync()


# Instantiate your custom bot instead of the basic Bot instance
my_bot = Infinity(command_prefix='/', intents=intents)

# Run the bot
my_bot.run(os.getenv("DISCORD_TOKEN"))
