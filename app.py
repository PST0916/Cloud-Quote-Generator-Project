import os
from datetime import datetime
import random
from flask import Flask, render_template

# 初始化 Flask 應用
app = Flask(__name__)

# 隨機勵志名言列表
QUOTES = [
    "努力不一定成功，但放棄一定失敗。",
    "別害怕成長，更別害怕改變。",
    "今天很殘酷，明天更殘酷，後天很美好，但絕大多數人都死在明天晚上。",
    "成功的秘訣是：目標專一，終生不渝。",
    "雲端運算，從未如此簡單！"
]

@app.route('/')
def home():
    # 獲取伺服器當前時間
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 隨機選擇一則名言
    quote = random.choice(QUOTES)
    
    # 渲染 HTML 模板並傳遞數據
    return render_template('index.html', server_time=current_time, quote=quote)

if __name__ == '__main__':
    # Cloud Run/App Engine 預設會設定 $PORT 環境變數，通常為 8080
    # 設置 host='0.0.0.0' 才能讓服務在容器內被外部存取
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)