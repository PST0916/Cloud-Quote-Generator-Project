# 使用輕量級的 Python 官方映像檔作為基礎
FROM python:3.10-slim

# 設定工作目錄
WORKDIR /app

# 將 requirements.txt 複製到工作目錄並安裝依賴
# 使用 --no-cache-dir 以減小最終映像檔大小
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 將專案的其他檔案複製到容器內
COPY . .

# Cloud Run 預設服務監聽 8080 端口，這裡聲明服務將會使用此端口
EXPOSE 8080

# 定義容器啟動時執行的指令。
# 使用 Gunicorn 作為生產級 WSGI 伺服器，啟動 app.py 中的 'app' 應用。
# $PORT 會在 Cloud Run 環境中自動設定為 8080
CMD exec gunicorn --bind :$PORT --workers 1 app:app