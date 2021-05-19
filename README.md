Discord Bot fürs Lesen und übersetzen von kleinen Bildern mit [tesseract](https://github.com/tesseract-ocr/tesseract), [openCV](https://opencv.org/) und [googleTrans](https://pypi.org/project/googletrans/)


# Vorbereitung


**Die Vorbereitung kann übersprungen werden indem [`setup.bat`](./setup.bat) gestartet wird**

Um alles nötige vorzubereiten sollten alle Packages in der requirements.txt Datei installiert werden

```cmd
pip install -r requirements.txt
```

Außerdem sollte eine `.env` Datei erstellt werden, um das zu machen erstellst du entweder eine neue Datei oder bennenst die [`.env.sample`](./.env.sample) zu `.env` um

In die `.env` packst du dann dein Token und wenn du willst deine eigene Farbe rein

```env
TOKEN=Dein Token
COLOR=0xDeineFarbe
```

# Discord Bot erstellen

Um den Discord Bot zu erstellen, gehe auf die [Developer Seite](https://discord.com/developers/applications) und erstelle eine neue Application

Geh dann links bei der Navigation zu `Bot` und zu `add Bot` und bestätige das ganze Zeugs. Dann kopier dir das Token.

Generier dir dann deinen OAuth2 Link. 

**Wichtig**

![](./docs/oauthSlash.png)

Dann den Bot zu einem Server hinzügen und die `index.py` Datei starten

```cmd
py -3 index.py
```