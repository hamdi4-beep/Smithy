import discord


class PaginationView(discord.ui.View):
    def __init__(self, update_callback):
        super().__init__()
        self.update_callback = update_callback

    @discord.ui.button(label='Previous', style=discord.ButtonStyle.secondary)
    async def previous(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_callback(interaction, -1)

    @discord.ui.button(label='Next', style=discord.ButtonStyle.secondary)
    async def next(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_callback(interaction, 1)
