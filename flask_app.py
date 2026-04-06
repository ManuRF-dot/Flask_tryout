from flask import Flask

app=Flask(__name__)

@app.route('/')
def hello_world():
    return"<P>Hello World: Welkom bij mijn eerste Flask app!</p>"