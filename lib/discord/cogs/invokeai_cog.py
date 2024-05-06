import discord
from discord.ext import commands

from lib.discord.views.single_image import ImageView
from lib.images.search.index import InvokeAIImageIndex
from lib.images.search.search import SearchEngine


class InvokeAiCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.image_index = InvokeAIImageIndex()
        self.search_engine = SearchEngine()

    @discord.app_commands.command(description="Create or update the index")
    async def index(self, interaction: discord.Interaction, restart: bool = False):
        # Start indexing
        await interaction.response.send_message("Indexing is offline only for now. This command is a stub")
        return
        await interaction.response.send_message("Indexing started. This can take up to an hour")
        await self.image_index.index_images(restart=restart)
        await interaction.response.send_message("Index Complete. For now...")

    @discord.app_commands.command(description="Browse images")
    async def search(self, interaction: discord.Interaction, keywords_comma_separated: str):
        image_paths = list(await self.search_engine.search(keywords_comma_separated))
        image_view = ImageView(image_paths)
        await image_view.display(interaction)

    @discord.app_commands.command(description="Generate")
    async def generate(self, interaction: discord.Interaction, args: str):
        await interaction.response.send_message(f'Generating with args: {args}')


async def setup(bot):
    print(f"{bot.user.name} is being loaded")
    await bot.add_cog(InvokeAiCog(bot), guilds=bot.guilds)
