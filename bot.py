import discord
import os
from discord.ext import commands
from dotenv import load_dotenv
import webserver

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
INTRO_CHANNEL_ID = int(os.getenv('INTRODUCTION_CHANNEL_ID'))
ROLE_ID = int(os.getenv('VERIFIED_ROLE_ID'))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot is ready as {bot.user}')

@bot.event
async def on_member_join(member):
    try:
        await member.send(f"Welcome to the server! Please give an intro on the <#{INTRO_CHANNEL_ID}> channel to unlock the server.")
    except discord.Forbidden:
        pass

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id == INTRO_CHANNEL_ID:
        role = message.guild.get_role(ROLE_ID)
        if role and role not in message.author.roles:
            await message.author.add_roles(role)
            await message.add_reaction("✅")
            try:
                await message.author.send(
                    f"Welcome! You are now verified.\n\n"
                    "Tip: Share your work and daily activities on the 'build in public' channel!"
                )
            except discord.Forbidden:
                pass

    await bot.process_commands(message)

webserver.keep_alive()
if __name__ == "__main__":
    bot.run(TOKEN)
