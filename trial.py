
import requests

SGG_GGL_SHEETS_URL="https://docs.google.com/spreadsheets/d/1AWfr6GLEnI8DDPW4mEWuJpui1l_HfScRCv0E8HPrBRU/edit?usp=sharing"
SGG_GGL_SHEETS_KEY= "AIzaSyCdnWA3u5nuERVV1OOQMg4w7XwhIwTF9DQ"

headers = {
            "Authorization": SGG_GGL_SHEETS_KEY
        }
response = requests.get(SGG_GGL_SHEETS_URL, headers=headers)
print(response)