from flask import Flask, request, render_template_string
import json, datetime, logging, os

os.makedirs('/var/log/honeypot', exist_ok=True)
app = Flask(__name__)
logging.basicConfig(filename='/var/log/honeypot/web_attacks.json', level=logging.INFO, format='%(message)s')

LOGIN_PAGE = """
<!doctype html>
<title>Portail Administration</title>
<h2>Connexion Administrateur</h2>
<form method="post">
  Utilisateur: <input type="text" name="username"><br>
  Mot de passe: <input type="password" name="password"><br>
  <input type="submit" value="Se connecter">
</form>
{% if error %}<p style="color:red">{{ error }}</p>{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
@app.route('/admin', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        event = {
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
            "source_ip": request.headers.get('X-Forwarded-For', request.remote_addr),
            "service": "web_honeypot",
            "path": request.path,
            "user_agent": request.headers.get('User-Agent', ''),
            "username": request.form.get('username', ''),
            "password": request.form.get('password', '')
        }
        logging.info(json.dumps(event))
        error = "Identifiants invalides."
    return render_template_string(LOGIN_PAGE, error=error)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
