from flask import Flask, request
import socket
app = Flask(__name__)
@app.route('/', methods=['GET','POST'])
def home():
    ip = ''
    if request.method == 'POST':
        site = request.form.get('site','')
        try:
            ip = socket.gethostbyname(site)
        except:
            ip = 'الموقع غلط'
    return f'<h1>اعرف IP اي موقع</h1><form method="post"><input name="site" placeholder="اكتب google.com"><button>هات ال IP</button></form><h2>{ip}</h2><p>عمل المبرمج Mohamed</p>'
app.run(host='0.0.0.0', port=5000)
