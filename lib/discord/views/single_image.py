import os

import discord

from lib.discord.views.pagination import PaginationView


class ImageView:
    def __init__(self, image_paths):
        self.image_paths = image_paths
        self.current_page = 0
        # Pass the method of ImageView as a callback to handle pagination updates
        self.pagination_view = PaginationView(self.update_page)
        self.total_pages = max(1, len(self.image_paths) // 10 + (1 if len(self.image_paths) % 10 > 0 else 0))

    async def update_page(self, interaction: discord.Interaction, direction: int):
        # Update the current page based on direction (-1 for previous, 1 for next)
        self.current_page += direction
        self.current_page = max(0, min(self.current_page, self.total_pages - 1))
        await self.display(interaction)

    async def display(self, interaction: discord.Interaction):
        start_index = self.current_page * 10
        end_index = min(start_index + 10, len(self.image_paths))
        files = [discord.File(path) for path in self.image_paths[start_index:end_index] if os.path.isfile(path)]

        embed = discord.Embed(title=f"Image Gallery", description=f"Page {self.current_page + 1} of {self.total_pages}",
                              color=0x0099ff)

        # Assuming the first image of the current page is to be displayed in the embed
        if files:
            embed.set_image(url=f"attachment://{os.path.basename(files[0].filename)}")

        # Check if this is the first response or a follow-up/edit
        if interaction.response.is_done():
            # Since the original response has been sent, we need to edit it
            await interaction.edit_original_response(content=None, embed=embed, attachments=files,
                                                     view=self.pagination_view)
        else:
            # Send the initial response with the embed and files attached
            await interaction.response.send_message(embed=embed, files=files, view=self.pagination_view)
