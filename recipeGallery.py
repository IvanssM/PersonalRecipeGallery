from flask import Flask
    
app = Flask(__name__)

# route decorator binds a function to a URL
@app.route('/')
def home():
    return 'Personal Recipe Gallery'

@app.route('/gallery')
def gallery():
    return 'My Gallery'