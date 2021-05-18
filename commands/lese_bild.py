import discord
from discord.ext import commands
from discord_slash import SlashCommand, SlashContext

import os
import pytesseract
import cv2
import requests

from config import color

pytesseract.pytesseract.tesseract_cmd = os.path.dirname(os.path.realpath(__file__)) + "\\..\\tesseract\\tesseract.exe"

def register(client: commands.Bot):
    slash: SlashCommand = client.slash
    @slash.slash(name="lese_bild", description="Wandelt ein Bild zu Text um", options=[{"name": "bild_link", "description": "Der Link zum Bild", "type": 3, "required": True}, 
        {"name": "sprache", "description": "Die Sprache vom Text", "type": 3, "required": False, 
            "choices": [
                { 'value': 'eng', 'name': 'Englisch' },
                { 'value': 'deu', 'name': 'Deutsch' },
                { 'value': 'fra', 'name': 'Französisch' },
                { 'value': 'jpn', 'name': 'Japanisch' }
    	    ]
        }], guild_ids=[814473329325899787])
    async def command(ctx: SlashContext, bild_link, sprache=None):
        try:
            await ctx.send(embed=discord.Embed(description=f"```{leseBild(bild_link, sprache)}```", color=color).set_image(url=bild_link))
        except TypeError:
            ctx.send('Anscheinend wird dieses Bild format nicht unterstützt!')
        except Exception as ex:
            await ctx.send("Oh oh, da ist ein Fehler aufgetreten! Versuche eventuell das Bild in verschiedene Teile zu spalten und diese einzeln zu benutzen")

def leseBild(bild_link, sprache = None):
    imgLink = os.path.dirname(os.path.realpath(__file__)) + "\\..\\bilder\\" + bild_link.split("/")[-1]
    with open(imgLink, 'wb') as f:
        f.write(requests.get(bild_link).content)
        f.close()
    img = cv2.imread(imgLink)
    
    texts = []
    texts.append(pytesseract.image_to_string(img, lang=sprache))
    # Einmal alles rotieren zum probieren
    
    # Bild drehen
    for x in range(3):
        cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
        readText = pytesseract.image_to_string(img, lang=sprache)
        if not texts[-1] == readText:
            texts.append(readText)
    # Datei löschen
    os.remove(imgLink)
    # Zurückgeben
    return ''.join(texts)