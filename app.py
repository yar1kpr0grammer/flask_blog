from datetime import datetime

from flask import Flask, redirect, render_template, request
from flask_sqlalchemy import SQLAlchemy

# ===================
# Настройка проекта
# ===================
app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///baza.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# ===================
# Таблицы
# ===================
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(60), nullable=False)
    content = db.Column(db.Text(), nullable=False)


# ===================
# Маршруты
# ===================


# Главная страница
@app.route("/")
def home():
    posts = Post.query.all()
    return render_template("index.html", posts=posts)


# Добавление поста
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "GET":
        return render_template("add.html")
    else:
        title = request.form.get("title")
        content = request.form.get("content")
        new_post = Post(title=title, content=content)
        db.session.add(new_post)
        db.session.commit()
        return redirect("/")


# Просмотр поста
@app.route("/post/<int:id>")
def view(id):
    post = db.session.get(Post, id)
    return render_template("post.html", post=post)


# Удаление поста
@app.route("/delete/<int:id>")
def delete(id):
    post = db.session.get(Post, id)
    db.session.delete(post)
    db.session.commit()
    return redirect("/")


# ===================
# Запуск
# ===================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
