
import os
import discord
from discord.ext import commands

TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Connected as {bot.user}")
    await bot.change_presence(
        activity=discord.Game("Blox Fruits 🍎")
    )

@bot.command()
async def ping(ctx):
    await ctx.send("Blox Fruits AI is online! 🤖")

@bot.command()
async def helpme(ctx):
    await ctx.send(
        "**Blox Fruits AI Commands**\n"
        "`!ping` - Check bot status\n"
        "`!helpme` - Show commands"
    )

bot.run(TOKEN)
