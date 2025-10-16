from flask import Flask, render_template

app = Flask(__name__)

# 模擬資料庫
posts = [
    {
        "id": 1,
        "title": "我的第一篇文章",
        "author": "Winnie",
        "content": "這是我用 Flask 寫的第一篇部落格文章！"
    },
    {
        "id": 2,
        "title": "學習 Flask",
        "author": "Winnie",
        "content": "Flask 是一個輕量級的 Python 網頁框架，非常適合初學者。"
    }
]

@app.route("/")
def index():
    return render_template("index.html", posts=posts)

@app.route("/post/<int:post_id>")
def post(post_id):
    # 透過 id 找出文章
    post = next((p for p in posts if p["id"] == post_id), None)
    if post:
        return render_template("post.html", post=post)
    else:
        return "找不到這篇文章", 404

if __name__ == "__main__":
    app.run(debug=True)
