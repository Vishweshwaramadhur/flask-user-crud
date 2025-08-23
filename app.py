from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

# ---------- Auth ----------
@app.route('/')
def home():
    return redirect(url_for('signin'))

@app.route('/signin')
def signin():
    return render_template('signin.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/forgot')
def forgot():
    return render_template('forgot.html')

# ---------- Dashboard ----------
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# ---------- Admin Only ----------
@app.route('/users')
def users():
    return render_template('users.html')

@app.route('/add_user')
def add_user():
    return render_template('add_user.html')

@app.route('/edit_user')
def edit_user():
    return render_template('edit_user.html')


if __name__ == '__main__':
    app.run(debug=True)
