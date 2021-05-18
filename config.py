"""
Einstellungen für den Bot
"""

import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TOKEN")
color = os.getenv("COLOR")