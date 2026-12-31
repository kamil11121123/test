import os
import sys
import discord
from discord.ext import commands

TOKEN = (
    os.getenv("DISCORD_SETUP_TOKEN")
    or os.getenv("TOKEN")
    or "MTU4ODI2NjM2MTM0MjI2NzU1Nw.Ge3V0N.QToZ-o7ZkMTSliBuU1xMjORXbiYsRlu6CL0WUM"
)

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.presences = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"[TEST] ONLINE jako {bot.user} (ID: {bot.user.id})")


if __name__ == "__main__":
    if not TOKEN or TOKEN == "WKLEJ_TOKEN_TUTAJ":
        print("[TEST] BRAK TOKENA — ustaw DISCORD_SETUP_TOKEN lub TOKEN w zmiennych środowiskowych.")
        sys.exit(1)
    try:
        bot.run(TOKEN)
    except discord.PrivilegedIntentsRequired:
        print("[TEST] BŁĄD: Włącz Presence, Server Members i Message Content Intent w Developer Portal.")
        sys.exit(1)
    except discord.LoginFailure:
        print("[TEST] BŁĄD: Nieprawidłowy token.")
        sys.exit(1)
    except Exception as e:
        print(f"[TEST] INNY BŁĄD: {type(e).__name__}: {e}")
        sys.exit(1)
