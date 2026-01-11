import os
from dotenv import load_dotenv
from flask import ctx
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Giriş yaptı:  {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith(bot.command_prefix):
        await bot.process_commands(message)
    else:
        await message.channel.send(message.content)

@bot.command()
async def about(ctx):
    await ctx.send('Bu discord.py kütüphanesi ile oluşturulmuş echo-bot!')

@bot.command("topla")
async def add(ctx, *sayilar):
    toplam = 0
    for sayi in sayilar:
        toplam += int(sayi) 
    await ctx.send(f'{sayilar} = {toplam}')

@bot.command()
async def çıkar(ctx, ilk_sayi: float, *diger_sayilar: float):
    sonuc = ilk_sayi
    for sayi in diger_sayilar:
        sonuc -= sayi
        
    await ctx.send(f"Islem Sonucu: {sonuc}")


bot.run(DISCORD_TOKEN)