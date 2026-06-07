# FastAPI + Nginx + Docker 開発環境テンプレート

Docker Compose を使用して、Nginx（リバースプロキシ）と FastAPI を連携させた、セキュアな Web API 開発環境のテンプレートです。
開発時はローカルのコード変更がリアルタイムにコンテナ内へ反映（ホットリロード）されます。

## 🚀 特徴
- **Nginx によるリバースプロキシ構成**: FastAPI（:8000）を直接公開せず、Nginx（:80/:443）がすべてのリクエストを受け取ります。
- **HTTPS（暗号化通信）対応**: 開発用の自己署名証明書を使用して、ローカル環境でも `https://` でのテストが可能です。
- **永続化ログ出力**: コンテナ内のログ（標準出力）に加え、ホスト側の `logs/app.log` にログファイルが自動生成・蓄積されます。
- **ZIPファイル対応**: 大容量ファイル（最大100MBまで）のアップロードに対応しています。

---

## 📁 ファイル構成

```text
fastapi_project/
├── main.py              # FastAPI のアプリケーションロジック（ログ設定、ZIP受付含む）
├── requirements.txt     # Python 依存ライブラリのリスト（fastapi, uvicorn, python-multipart）
├── Dockerfile           # FastAPI コンテナ用のビルド手順書
├── docker-compose.yml   # コンテナ一括管理・ボリューム同期・ポート設定
├── .gitignore           # Git 管理から証明書やログを除外する設定
├── logs/
│   └── .gitkeep         # 空のログフォルダを Git に保持するためのファイル
└── nginx/
    ├── default.conf     # Nginx のリバースプロキシ・SSL・ファイル制限設定
    ├── server.crt       # 【ローカル生成】自己署名証明書本体（Git除外対象）
    └── server.key       # 【ローカル生成】証明書の秘密鍵（Git除外対象）

🛠️ 使い方（起動手順）
1. 開発用証明書の作成
初回のみ、nginx フォルダ配下で以下のコマンドを実行し、自己署名証明書を生成してください。
Windows環境（PowerShell）の場合は、Dockerの使い捨てコンテナを利用して生成できます。

Bash
cd nginx

docker run --rm -v ${PWD}:/export alpine sh -c "apk add --no-cache openssl && openssl req -x509 -nodes -days 3650 -newkey rsa:2048 -keyout /export/server.key -out /export/server.crt -subj '/C=JP/ST=Tokyo/L=Minato/O=Development/CN=localhost'"

cd ..

2. コンテナの起動
プロジェクトのルートディレクトリで以下のコマンドを実行します。

Bash
# 初回・またはライブラリ追加時（ビルドを挟む場合）
docker compose up --build

# 2回目以降（バックグラウンドで起動する場合）
docker compose up -d

3. API へのアクセス
ブラウザを開き、以下のURLにアクセスしてください。

API 自動生成ドキュメント (Swagger UI): https://localhost/docs

ルートパスのエンドポイント: https://localhost/

⚠️ 注意: 自己署名証明書を使用しているため、ブラウザアクセス時に「接続する前にプライバシーを確認してください」という警告画面が出ます。これは仕様です。「詳細設定」 ➔ 「localhost に進む（安全ではありません）」 をクリックして進めてください（通信自体は暗号化されています）。

4. ログの確認
APIへのアクセスログやカスタムログは、ホスト（PC）側の以下のファイルにリアルタイムで書き込まれます。

logs/app.log

コンテナのログをターミナルで追いかけたい場合は以下を実行します。

Bash
docker compose logs -f

5. コンテナの停止
Bash
docker compose down


作成した証明書を指定して安全に通信する
① ルートパス (GET /) へのリクエスト
Bash
curl --cacert nginx/server.crt https://localhost/

② ZIPファイルを添付する (POST /upload-zip) リクエスト
Bash
curl --cacert nginx/server.crt -X POST https://localhost/upload-zip -F "file=@/path/to/your/file.zip"