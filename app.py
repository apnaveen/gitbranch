
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! Welcome to my Python application."

@app.route('/health')
def health():
    return "Application is running successfully!"

if __name__ == '__main__':
    app.run(host='1.1.1.1', port=6000)
