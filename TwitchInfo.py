import requests
import json
import os
import threading, webbrowser
from server import app, gettoken, UserToken


YOUR_TWITCH_NAME = os.getenv('YOUR_TWITCH_NAME')
TWITCH_CLIENT_ID = os.getenv('TWITCH_CLIENT_ID')
TWITCH_CLIENT_SECRET = os.getenv('TWITCH_CLIENT_SECRET')

path = os.listdir('./session')  

if 'token_store.txt' not in path:
    webbrowser.open(f'https://id.twitch.tv/oauth2/authorize?response_type=token+id_token&client_id={TWITCH_CLIENT_ID}&redirect_uri=https://localhost:5000&scope=openid')
    app.run(host='localhost', port=5000, ssl_context=('cert.pem', 'key.pem')) 

def loadtoken():
    with open ('./session/token_store.txt', 'r') as f:
        data = json.load(f)
        return data

tokens = loadtoken()

token = tokens.get('token')
token_type = tokens.get('token_type')

headers = {
    'Authorization': f'{token_type} {token}',
    'Client-Id': f'{TWITCH_CLIENT_ID}',
}

params = {
    'user_login': [
        f'{YOUR_TWITCH_NAME}'
    ],
}

response = requests.get('https://api.twitch.tv/helix/streams', params=params, headers=headers)
jsondata = response.json()
print (jsondata)


def checkUser():
    try :
        if 'data' in jsondata:
            if jsondata["data"][0]["type"] != "":
                return True
            else:
                return False
    
    except Exception as e:
        return False

def getUserlogin():
    try:
        if 'data' in jsondata:
            if jsondata["data"][0]["type"] != "":
               userlogin = jsondata["data"][0]["user_login"]
               return userlogin
    except:
        return False

def getTitle():
    try:
        if 'data' in jsondata:
            if jsondata["data"][0]["type"] != "":
               streamtitle = jsondata["data"][0]["title"]
               return streamtitle
    except:
        return False 

