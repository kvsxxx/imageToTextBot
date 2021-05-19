import os
import shutil
from zipfile import ZipFile
from re import search

#region requirements
os.system('py -3 -m pip install -r requirements.txt')
#endregion

#region env
os.rename('.env.sample', '.env')
#endregion

#region tesseract
#region joining parts
zipContent = bytearray()
for x in [file for file in os.listdir('zip') if search(r'tesseract.zip.0\d\d', file)]:
    with open('zip\\' + x, 'rb') as f:
        zipContent += f.read()
        f.close()
with open('zip\\tesseract.zip', 'wb') as f:
    f.write(zipContent)
    f.close()
#endregion joining parts

with ZipFile('./zip/tesseract.zip', 'r') as zip:
    for x in zip.infolist():
        print(x.filename)
        zip.extract(x, path='./')

#region aufräumen
shutil.rmtree("./zip/")
#endregion aufräumen
#endregion