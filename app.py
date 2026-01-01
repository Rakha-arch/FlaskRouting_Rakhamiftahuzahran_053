from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy user untuk validasi login
USER_DATA = {
    "admin": "123",
    "user": "password"
}

@app.route('/', methods=['GET', 'POST'])
def login():
    pesan = ""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Validasi sederhana
        if username in USER_DATA and USER_DATA[username] == password:
            return redirect(url_for('dashboard', user=username))
        else:
            pesan = "Username atau password salah."
    return render_template('login.html', pesan=pesan)

@app.route('/dashboard/<user>')
def dashboard(user):
    return f"<h2>Selamat datang, {user}!</h2><p>Anda berhasil login.</p>"

if __name__ == '__main__':
    app.run(debug=True)