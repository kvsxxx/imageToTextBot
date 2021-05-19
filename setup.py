import os
import shutil
from zipfile import ZipFile

#region requirements
os.system('py -3 -m pip install -r requirements.txt')
#endregion

#region env
os.rename('.env.sample', '.env')
#endregion

#region tesseract
#region joining parts
if os.name == "nt":
    os.system('more ./zip/tesseract.zip.* > ./zip/tesseract.zip')
elif os.name == 'posix':
    os.system('cat /zip/tesseract.zip.* > /zip/tesseract.zip')
#endregion joining parts
ZipFile("./zip/tesseract.zip", mode='r').extractall("./")

#region aufräumen
shutil.rmtree("./zip/")
#endregion aufräumen
#endregion