from typing import List

import discord
from discord.ext import commands


class ForumManager(commands.Cog):
    """
    A cog for managing forum channels and tags within Discord guilds.
    """

    def __init__(self, bot):
        self.bot = bot

    async def get_channel_by_name(self, guild, channel_name):
        """
        Retrieves a channel in the specified guild by its name.

        :param guild: The guild to search the channel in.
        :type guild: discord.Guild
        :param channel_name: The name of the channel.
        :type channel_name: str
        :return: The channel if found, None otherwise.
        :rtype: discord.abc.GuildChannel or None
        """
        for channel in guild.channels:
            if channel.name == channel_name and isinstance(channel, discord.ForumChannel):
                return channel
        return None

    @commands.command(name="create_tag", help="Creates a tag in a specified forum channels.")
    async def create_tag(self, ctx, names: List[str], tag_name: str, *, emoji: str):
        """
        Creates a forum tag in the specified forum channels.

        :param ctx: The context in which the command is being called.
        :type ctx: commands.Context
        :param names: The names of the forum channels.
        :type names: List[str]
        :param tag_name: The name of the tag to create.
        :type tag_name: str
        :param emoji: The emoji associated with the tag.
        :type emoji: str
        """
        for channel_name in names:
            channel = await self.get_channel_by_name(ctx.guild, channel_name)
            if channel:
                emoji_object = discord.PartialEmoji.from_str(emoji)
                tag = await channel.create_forum_tag(name=tag_name, emoji=emoji_object)
                await ctx.send(f'Tag "{tag.name}" created successfully in {channel_name} with emoji {tag.emoji}')
            else:
                await ctx.send(f'The channel "{channel_name}" is not a forum channel or does not exist.')

    @commands.command(name="list_tags", help="Lists all tags in a specified forum channels.")
    async def list_tags(self, ctx, names: List[str]):
        """
        Lists all tags in the specified forum channels.

        :param ctx: The context in which the command is being called.
        :type ctx: commands.Context
        :param names: The names of the forum channels.
        :type names: List[str]
        """
        for channel_name in names:
            channel = await self.get_channel_by_name(ctx.guild, channel_name)
            if channel:
                tags = channel.tags
                if tags:
                    tags_description = "\n".join(f"{tag.name}: {tag.emoji}" for tag in tags)
                    await ctx.send(f"Tags in {channel_name}:\n{tags_description}")
                else:
                    await ctx.send(f"No tags found in {channel_name}.")
            else:
                await ctx.send(f'The channel "{channel_name}" is not a forum channel or does not exist.')

    @commands.command(name="delete_tag", help="Deletes a tag from a specified forum channels.")
    async def delete_tag(self, ctx, names: List[str], tag_name: str):
        """
        Deletes a tag from the specified forum channels.

        :param ctx: The context in which the command is being called.
        :type ctx: commands.Context
        :param names: The names of the forum channels.
        :type names: List[str]
        :param tag_name: The name of the tag to delete.
        :type tag_name: str
        """
        for channel_name in names:
            channel = await self.get_channel_by_name(ctx.guild, channel_name)
            if channel:
                tag = discord.utils.get(channel.tags, name=tag_name)
                if tag:
                    await tag.delete()
                    await ctx.send(f'Tag "{tag_name}" has been deleted from {channel_name}.')
                else:
                    await ctx.send(f'Tag "{tag_name}" not found in {channel_name}.')
            else:
                await ctx.send(f'The channel "{channel_name}" is not a forum channel or does not exist.')


async def setup(bot):
    await bot.add_cog(ForumManager(bot))
