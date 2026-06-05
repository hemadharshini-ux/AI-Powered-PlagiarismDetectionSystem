from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home
@app.route('/')
def home():
    return redirect('/login')


# Register
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(username,password) VALUES(?,?)",
                (username, password)
            )

            conn.commit()
            conn.close()

            return redirect('/login')

        except:
            conn.close()
            return "Username Already Exists"

    return render_template("register.html")


# Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            return redirect('/dashboard')

        return "Invalid Username or Password"

    return render_template("login.html")


# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


# Upload Page
@app.route('/upload')
def upload():
    return render_template('upload.html')


# Check Plagiarism
@app.route('/check', methods=['POST'])
def check():

    text1 = request.form['text1']
    text2 = request.form['text2']

    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())

    if len(words1 | words2) == 0:
        score = 0
    else:
        score = round(
            len(words1 & words2) /
            len(words1 | words2) * 100,
            2
        )

    return render_template(
        'report.html',
        score=score
    )


if __name__ == '__main__':
    app.run(debug=True)