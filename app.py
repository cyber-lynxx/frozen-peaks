from flask import Flask, render_template, redirect, url_for, abort
import os
from gen_email import generate_email
from jinja2 import TemplateNotFound

api_key = os.getenv("API_KEY")
app = Flask(__name__)

@app.route("/")
def route_index():
    return redirect("index")

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/text")
def get_text():
    return generate_email(), 200, {"Content-Type": "text/plain"}

@app.route("/number")
def get_number():
    return str(gen_num), 200, {"Content-Type": "text/plain"}

@app.route("/<name>")
def route(name):
    try:
        return render_template(f"{name}.html")
    except TemplateNotFound:
        abort(404)

if __name__ == "__main__":
    app.run()
