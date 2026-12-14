from pathlib import Path
from flask import Flask, send_from_directory

ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(ROOT / 'public' / 'static'), static_url_path='/static')

@app.get('/')
def home():
    return send_from_directory(ROOT, 'index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
