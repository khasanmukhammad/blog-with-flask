import hashlib

from flask import (
    Flask, 
    render_template, 
    request, 
    session, 
    redirect
)
from articles import Article

app = Flask(__name__)
app.secret_key = "thisisverysecret"

users = {
    "admin": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
}
articles = Article.all()

@app.route("/")
def blog():
    return render_template("blog.html", articles=articles)

@app.get("/admin")
def admin_page():
    if "user" in session:
        return "you are already authenticated"

    return render_template("login.html")

@app.get("/logout")
def logout():
    del session["user"]
    return "logged out"

@app.post("/admin")
def admin_login():
    username = request.form["username"]
    password = request.form["password"]

    if username not in users:
        return render_template("login.html", error="username/password incorrect")

    hashed = hashlib.sha256(password.encode()).hexdigest()

    if users[username] != hashed:
        return render_template("login.html", error="username/password incorrect")

    session["user"] = username
    return "you are now authenticated"

@app.route("/blog/<slug>")
def article(slug: str):
    if slug not in articles:
        return "article not found", 404

    article = articles[slug]
    return render_template("article.html", article=article)

@app.route('/publish')
def publish():
    if "user" not in session:
        return redirect('/admin')

    return render_template("publish.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4300, debug=True)