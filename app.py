from flask import Flask, render_template, url_for
import os, random

app = Flask(__name__)

@app.route('/')
def index():
    gif_folder = os.path.join('static', 'gifs')
    gifs = os.listdir(gif_folder)
    chosen = random.choice(gifs)
    gif_url = url_for('static', filename=f'gifs/{chosen}')
    print(f"Chosen GIF: {chosen}")  # Para verificar en logs
    return render_template('index.html', gif_url=gif_url)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
