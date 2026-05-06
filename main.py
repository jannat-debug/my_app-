from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime

app = Flask(__name__, template_folder='my_app/templates')
app.secret_key = "your_secret_key_here_123"
# --------------------------------------
# قاعدة البيانات
# --------------------------------------
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    # جدول المستخدمين الذين سجلوا دخولهم
    c.execute('''
        CREATE TABLE IF NOT EXISTS logins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            code TEXT,
            ip TEXT,
            login_time TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# --------------------------------------
# الصفحة الرئيسية (تسجيل الدخول)
# --------------------------------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        code = request.form['code']
        ip = request.remote_addr
        login_time = datetime.now()

        # حفظ في قاعدة البيانات
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute("INSERT INTO logins (username, code, ip, login_time) VALUES (?, ?, ?, ?)",
                  (username, code, ip, login_time))
        conn.commit()
        conn.close()

        return redirect(url_for('success'))

    return render_template('index.html')

# --------------------------------------
# صفحة النجاح بعد تسجيل الدخول
# --------------------------------------
@app.route('/success')
def success():
    return "<h3>✅ تم تسجيل دخولك بنجاح! سيتم إعلام المسؤول.</h3><a href='/'>العودة</a>"

# --------------------------------------
# صفحة المشرف (أنتِ فقط) - تعرض كل من دخل
# --------------------------------------
@app.route('/admin')
def admin():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT * FROM logins ORDER BY login_time DESC")
    data = c.fetchall()
    conn.close()
    return render_template('admin.html', logins=data)

# --------------------------------------
# تشغيل التطبيق
# --------------------------------------
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)