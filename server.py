from flask import Flask, render_template, request, redirect, url_for
import webbrowser
import requests
import threading
import json

app = Flask(__name__)

UserToken = {}

@app.route('/')
def Homepage():
    try:
        return render_template('index.html')
        
    except Exception as e:
        print(f"Error opening web browser: {e}")

@app.route('/redirect', methods=['POST'])
def gettoken():
    token = request.form.get('token')
    token_type = request.form.get('token_type')
    username = request.form.get('username')
    UserToken['token'] = token
    UserToken['token_type'] = token_type.capitalize()
    UserToken['username'] = username

    with open("./session/token_store.txt", "w") as f:
        json.dump(UserToken, f)

    shutdown_func = request.environ.get('werkzeug.server.shutdown')
    threading.Thread(target=shutdown_func).start()
    return "You can close this tab now."
