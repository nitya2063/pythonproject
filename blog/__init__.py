from flask import Flask
app = Flask(__name__)
app.config['SECRET_KEY']='kinjalaasfa'
from blog import routes