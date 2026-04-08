from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    name = request.form['name']   # important: use ['name']

    # DEBUG: check if route is hit
    print("Login clicked, name =", name)

    return redirect(url_for('dashboard', username=name))

@app.route('/dashboard')
def dashboard():
    name = request.args.get('username')
    return render_template('dashboard.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)