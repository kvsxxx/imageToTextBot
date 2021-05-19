Discord Bot fürs Lesen und übersetzen von kleinen Bildern mit [tesseract](https://github.com/tesseract-ocr/tesseract), [openCV](https://opencv.org/) und [googleTrans](https://pypi.org/project/googletrans/)


# Vorbereitung


**Die Vorbereitung kann übersprungen werden indem [`setup.py`](./setup.py) gestartet wird**

```cmd
py -3 setup.py
```

Das Setup macht die Schritte alle automatisch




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

Dann musst du tesseract entpacken. In dem [zip](./zip) Ordner ist tesseract gesplittet. Einfach zusammenjoinen und den `tesseract` Ordner dann zum [höchsten Ordner hier](./) verschieben

Der Ordner vom Bot sollte dann ungefähr so aussehen:


```
    |----- bilder
                Die Bilder die runtergeladen werden zur übersetzung
    |----- commands
                Der Ordner mit den Befehlen
    |----- docs
                Dinge für die Readme hier
    |----- tesseract
                Tesseract executeables
    |----- tools
                Tools die in der Konsole ausgeführt werden können
    |----- zip
                Der Ordner sollte gelöscht werden nachdem tesseract entpackt wurde
    |------ index.py
                ...
```

# Discord Bot erstellen

Um den Discord Bot zu erstellen, gehe auf die [Developer Seite](https://discord.com/developers/applications) und erstelle eine neue Application

Geh dann links bei der Navigation zu `Bot` und zu `add Bot` und bestätige das ganze Zeugs. Dann kopier dir das Token und pack es in die `.env` Datei

Generier dir dann deinen OAuth2 Link und lad den Bot zu irgendeinem Server ein

**Wichtig**

![](./docs/oauthSlash.png)



Dann den Bot zu einem Server hinzügen und die `index.py` Datei starten

```cmd
py -3 index.py
```