"""
Einstellungen für den Bot
"""

import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TOKEN")
color = int(os.getenv("COLOR"), 16 if os.getenv("COLOR").startswith('0x') else 10)