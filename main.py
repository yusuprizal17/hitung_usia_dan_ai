import os
import requests
from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# URL default Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:1b"


def ai_call(year):
    try:
        prompt = f"Berikan 1 fakta dunia yang paling menarik yang terjadi pada tahun {year}"

        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()

        result = response.json()
        return result.get("response", "AI tidak memberikan jawaban.")

    except Exception as e:
        return f"Maaf, AI tidak tersedia saat ini. ({e})"


@app.route('/')
def main():
    return render_template('index.html')


@app.route('/usia', methods=['GET', 'POST'])
def cek_usia():
    if request.method == 'POST':
        tahun_lahir = int(request.form['tahun_lahir'])
        tahun_sekarang = datetime.now().year
        usia = tahun_sekarang - tahun_lahir

        ai_output = ai_call(tahun_lahir)

        print(ai_output)

        return render_template(
            "cek_usia.html",
            usia=usia,
            tahun_lahir=tahun_lahir,
            ai_output=ai_output
        )

    return render_template('cek_usia.html', usia=None)


if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(host="0.0.0.0", port=5000, debug=True)
