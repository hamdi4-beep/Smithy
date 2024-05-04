from discord.ext import commands


class DebugCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_connect(self):
        print("Connected, logging in")

    @commands.Cog.listener()
    async def on_ready(self):
        print(f'Logged in as {self.bot.user.name}')


async def setup(bot):
    await bot.add_cog(DebugCog(bot))
