import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from database.db import initialize_database
from commands.setup_server import setup_server
from commands.player import register_player_commands
from commands.admin_panels import register_admin_commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

class OperacaoZero(commands.Bot):
    async def setup_hook(self):
        initialize_database()
        self.tree.add_command(setup_server)
        register_player_commands(self.tree)
        register_admin_commands(self.tree)
        await self.tree.sync()

bot = OperacaoZero(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"OPERAÇÃO ZERO conectado como {bot.user}")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN não foi configurado no arquivo .env")

bot.run(TOKEN)
