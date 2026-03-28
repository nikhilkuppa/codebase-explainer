from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)
DOC_ROOT = "/Users/nikhilkuppa/Documents/sleepiz_gitlab"  # Update this

def collect_readmes(base_path):
    readmes = []
    for root, _, files in os.walk(base_path):
        for file in files:
            if file.startswith("README") and file.endswith(".md"):
                rel_path = os.path.relpath(os.path.join(root, file), base_path)
                readmes.append(rel_path)
    return readmes

@app.route('/')
def index():
    readmes = collect_readmes(DOC_ROOT)
    return render_template("index.html", readmes=readmes)

@app.route('/readme/<path:filename>')
def show_readme(filename):
    return send_from_directory(DOC_ROOT, filename)

if __name__ == "__main__":
    app.run(debug=True)
