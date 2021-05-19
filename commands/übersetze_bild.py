import discord
from discord.ext import commands
from discord_slash import SlashCommand, SlashContext

from googletrans import Translator

from config import color
from commands.lese_bild import leseBild

trans = Translator()

def register(client: commands.Bot):
    slash: SlashCommand = client.slash
    @slash.slash(name="übersetze_bild", description="Übersetzt den Text auf einem Bild", 
        options=[
            {"name": "bild_link", "description": "Der Link vom Bild was übersetzt werden soll", "type": 3, "required": True}, 
            {"name": "bild_sprache", "description": "Die Sprache auf dem Bild", "type": 3, "required": True,
                "choices": [
                    { "value": "eng", "name": "Englisch" },
                    { "value": "jpn", "name": "Japanisch" },
                    { "value": "deu", "name": "Deutsch" },
                    { "value": "fra", "name": "Französisch" }
                ]
            }, 
            {"name": "ziel_sprache", "description": "Die Sprache in die übersetzt werden soll", "type": 3, "required": False, 
            "choices": [
                    { "value": "en", "name": "Englisch" },
                    { "value": "ja", "name": "Japanisch" },
                    { "value": "de", "name": "Deutsch" },
                    { "value": "fr", "name": "Französisch" }
                ]
            }
        ], guild_ids=[814473329325899787])
    async def command(ctx: SlashContext, bild_link, bild_sprache = 'en', ziel_sprache = 'de'):
        await ctx.defer()
        # Bildtext auslesen
        bildText = leseBild(bild_link, bild_sprache)
        # Bildtext übersetzen
        translated = trans.translate(bildText, dest=ziel_sprache, src=tesseractToTranslate(bild_sprache))

        await ctx.send(embed=discord.Embed(color=color).add_field(name=TranslateToText(translated.src), value=f"```{bildText}```").add_field(name=TranslateToText(translated.dest), value=f"```{translated.text}```").set_image(url=bild_link).set_thumbnail(url=client.user.avatar_url))

def tesseractToTranslate(sourceStr):
    if sourceStr == "eng":
        return "en"
    elif sourceStr == "jpn":
        return "ja"
    elif sourceStr == "deu":
        return "de"
    elif sourceStr == "fra":
        return "fr"
    else:
        return "auto"


def TranslateToText(sourceStr):
    if sourceStr == "en":
        return "Englisch"
    if sourceStr == "ja":
        return "Japanisch"
    if sourceStr == "de":
        return "Deutsch"
    if sourceStr == "fr":
        return "Französisch"