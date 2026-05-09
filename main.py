from flask import Flask, request, redirect, render_template
import json
import random
import string
import os

app = Flask(__name__)

FILE = "urls.json"

# Load data
def load_urls():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

# Save data
def save_urls(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Generate short code
def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route('/', methods=['GET', 'POST'])
def home():
    short_url = None

    if request.method == 'POST':
        long_url = request.form['url']
        data = load_urls()

        code = generate_code()
        while code in data:
            code = generate_code()

        data[code] = long_url
        save_urls(data)

        short_url = request.host_url + code

    return render_template('index.html', short_url=short_url)
#redirects to main url
@app.route('/<code>')
def redirect_url(code):
    data = load_urls()

    if code in data:
        return redirect(data[code])
    return "URL not found"

if __name__ == '__main__':
    app.run(debug=True)