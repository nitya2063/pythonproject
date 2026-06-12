from flask import Flask
app= Flask(__name__)
@app.route("/")
def hello_world():
    return "<p> Hello, vaiiiiii</p>"

@app.route("/hii")
def hello():
    return "<p> Nitya</p>"