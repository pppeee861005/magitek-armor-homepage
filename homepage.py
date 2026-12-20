####################################################################
# Python x AI Agent
# Flask 框架
#
# [專案]
# 你的首頁
#
# 問題：請詳閱附件 ReadMe_Homepage.pdf 說明
#       請設計自己的首頁，向全世界展示你的見聞或想法！網頁內容
#       不拘，可以是自媒體、遊記、美食、產品介紹等等。
#
#       如果還不熟悉網頁設計，請用最簡單的 HTML 建立首頁。
#       可以參考網址如：
#       https://cocopipihowchow.pythonanywhere.com/ 等。
#
#   1) 網頁內容需包含：文字、圖像、URL連結
#   2) 測試階段網頁顯示於 http://127.0.0.1:5000 (localhost:5000)
#####################################################################

from flask import Flask, render_template_string, url_for

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>魔導裝甲</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: "Microsoft JhengHei", "PingFang TC", sans-serif;
            background: linear-gradient(135deg, #1a1625 0%, #2d223c 50%, #141a29 100%);
            color: #f0e6d2;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 24px;
        }
        .card {
            max-width: 720px;
            width: 100%;
            background: rgba(25, 22, 35, 0.92);
            border: 1px solid #c8a258;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.6), 0 0 24px rgba(200, 162, 88, 0.2);
        }
        .hero-img {
            width: 100%;
            display: block;
            max-height: 440px;
            object-fit: cover;
            border-bottom: 2px solid #c8a258;
        }
        .content {
            padding: 28px 32px;
        }
        h1 {
            font-size: 2rem;
            color: #f3d286;
            margin-bottom: 16px;
            letter-spacing: 2px;
        }
        p {
            font-size: 1.1rem;
            line-height: 1.8;
            color: #e4dcc8;
            margin-bottom: 24px;
        }
        .btn {
            display: inline-block;
            padding: 12px 24px;
            background: linear-gradient(135deg, #c8a258, #9e7835);
            color: #16131d;
            font-weight: bold;
            text-decoration: none;
            border-radius: 8px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 18px rgba(200, 162, 88, 0.45);
        }
    </style>
</head>
<body>
    <main class="card">
        <img class="hero-img" src="{{ img_url }}" alt="魔導裝甲">
        <div class="content">
            <h1>魔導裝甲</h1>
            <p>魔導裝甲是一種集合蒸氣機，魔法，機甲等科幻又魔幻的裝備，他是用魔法驅動，但看起來又像是機器人，既迷人又危險。</p>
            <a class="btn" href="https://gnn.gamer.com.tw/detail.php?sn=231022" target="_blank" rel="noopener noreferrer">
                前往相關報導（巴哈姆特 GNN）
            </a>
        </div>
    </main>
</body>
</html>
"""


@app.route("/")
def home():
    img_url = url_for("static", filename="23985d2e268cf5ec658329fdad1g1fv5.jpg")
    return render_template_string(HTML_TEMPLATE, img_url=img_url)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)



