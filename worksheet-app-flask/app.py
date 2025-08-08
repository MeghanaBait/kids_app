from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return "<h2>Login Page Placeholder</h2>"

@app.route('/signup')
def signup():
    return "<h2>Signup Page Placeholder</h2>"

if __name__ == '__main__':
    app.run(debug=True)