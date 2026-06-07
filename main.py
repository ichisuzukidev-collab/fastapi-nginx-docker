import logging
from logging.handlers import RotatingFileHandler
from fastapi import FastAPI

# --- ログの基本設定 ---
logger = logging.getLogger("fastapi-app")
logger.setLevel(logging.INFO)

# 共通のログフォーマット
log_format = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s", datefmt="%Y-%m-%d %H:%M:%S")

# 設定1. コンテナの標準出力（ターミナル画面用）
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(log_format)
logger.addHandler(stream_handler)

# 設定2. ログファイル出力用（1MBごとに最大5個まで世代管理）
file_handler = RotatingFileHandler(
    "/app/logs/app.log",        # コンテナ内の保存先パス
    maxBytes=1024 * 1024,       # 1MB
    backupCount=5,              # 過去5個まで保存
    encoding="utf-8"
)
file_handler.setFormatter(log_format)
logger.addHandler(file_handler)
# ----------------------

app = FastAPI()

@app.get("/")
def read_root():
    logger.info("ルートパス（/）にアクセスがありました。")
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    logger.info(f"アイテム詳細（/items/{item_id}）にアクセスがありました。クエリ: q={q}")
    return {"item_id": item_id, "q": q}