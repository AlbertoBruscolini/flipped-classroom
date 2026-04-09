from flask import Flask, render_template
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

@app.route('/')
def index():
    # Demo di hashing password per la sezione sicurezza
    password_esempio = "MiaPassword123"
    hash_esempio = generate_password_hash(password_esempio)
    verifica_ok = check_password_hash(hash_esempio, password_esempio)
    verifica_fail = check_password_hash(hash_esempio, "PasswordSbagliata")
    
    return render_template('index.html', 
                           password_esempio=password_esempio,
                           hash_esempio=hash_esempio,
                           verifica_ok=verifica_ok,
                           verifica_fail=verifica_fail)

# --- DEMO API ENDPOINTS ---
@app.route('/api/v1/posts', methods=['GET'])
def api_get_posts():
    """Endpoint GET - Restituisce una lista di post (simulata)"""
    posts = [
        {"id": 1, "titolo": "Primo Post", "autore": "Mario"},
        {"id": 2, "titolo": "Secondo Post", "autore": "Luigi"},
    ]
    return {"status": "success", "data": posts}, 200

@app.route('/api/v1/posts/<int:post_id>', methods=['GET'])
def api_get_post(post_id):
    """Endpoint GET - Restituisce un singolo post"""
    post = {"id": post_id, "titolo": f"Post #{post_id}", "autore": "Mario"}
    return {"status": "success", "data": post}, 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)