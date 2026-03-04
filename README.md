# OpenClaw — BTC価格アラート Discord Bot

BTC/USDTの価格をBybit公開APIから60秒ごとに取得して、設定した閾値を超えたらDiscordに通知するbot。
Mac mini M4で常時稼働させる想定。

## 何ができるか

- BTC/USDT価格を60秒間隔で自動取得（Bybit v5公開API、認証不要）
- 上限・下限の閾値を `.env` で設定できる
- 閾値を超えたらDiscordの指定チャンネルに日本時間付きでアラート送信
- 一度通知したら、価格が閾値内に戻るまで再通知しない（連続通知防止）
- 起動時に設定値のバリデーション（トークン未設定、閾値の大小関係チェック）

## セットアップ

### 前提条件

| 必要なもの | 説明 |
|-----------|------|
| Python 3.10以上 | bot.pyの実行環境 |
| macOS（Mac mini M4 16GB） | 常時稼働マシン |
| Discord Botトークン | Discord Developer Portalで取得 |
| Discord チャンネルID | 通知先チャンネルのID |

### インストールと起動

```bash
cd 10_プロジェクト/openclaw/

# 1. 依存パッケージをインストール
pip install -r requirements.txt

# 2. 環境変数を設定
cp .env.example .env
# .env をエディタで開いて値を入力（下の「環境変数」を参照）

# 3. 起動
python bot.py
```

### 環境変数（.env）

`.env.example` をコピーして `.env` を作り、以下の値を設定する。

| 変数名 | 説明 | デフォルト |
|--------|------|-----------|
| `DISCORD_BOT_TOKEN` | Discord Developer Portal > Bot > Reset Token で取得 | （必須） |
| `DISCORD_CHANNEL_ID` | 通知先チャンネルのID（チャンネル右クリック > IDをコピー） | （必須） |
| `BTC_UPPER_THRESHOLD` | 上限アラート（USD）。この価格を超えたら通知 | 100000 |
| `BTC_LOWER_THRESHOLD` | 下限アラート（USD）。この価格を下回ったら通知 | 50000 |
| `CHECK_INTERVAL_SEC` | 価格チェックの間隔（秒） | 60 |

Discord Developer PortalでのBot作成手順は `docs/setup-guide.md` に詳しく書いてある。

## 使い方

```bash
python bot.py
```

起動すると以下のログが出る:

```
2026-03-04 10:00:00 [INFO] Starting OpenClaw BTC Price Alert Bot...
2026-03-04 10:00:00 [INFO] Config: upper=$100,000, lower=$50,000, interval=60s, channel=123456789
2026-03-04 10:00:01 [INFO] Bot logged in as BotName#1234 (ID: 987654321)
2026-03-04 10:00:01 [INFO] Price check loop started. Channel: #btc-alerts
2026-03-04 10:01:01 [INFO] BTC/USDT: $87,234.56
```

価格が閾値を超えると、Discordに以下のようなメッセージが飛ぶ:

```
**[BTC上限アラート]** $100,234.56
設定閾値 $100,000 を超えました
時刻: 2026-03-04 15:30:00 (JST)
```

## 技術スタック

- **Python** — メイン言語
- **discord.py** — Discord Bot API（メッセージ送信、チャンネル操作）
- **requests** — Bybit APIへのHTTPリクエスト
- **python-dotenv** — `.env` ファイルから環境変数を読み込み
- **Bybit v5 公開API** — BTC/USDTの現在価格を取得（認証不要、レート制限あり）

## ファイル構成

```
openclaw/
├── bot.py                                 # BTC価格アラートBot本体
├── requirements.txt                       # Pythonパッケージ一覧
├── .env.example                           # 環境変数テンプレート
├── .env                                   # 実際の環境変数（git管理外）
├── .gitignore                             # .env等を除外
├── CLAUDE.md                              # プロジェクト状況（AIが読む用）
├── README.md                              # これ
├── docs/
│   ├── setup-guide.md                     # セットアップ手順（詳細版）
│   └── security.md                        # セキュリティ対策
├── OpenClaw_初期投資手法_v1.md             # 3フェーズ投資計画
├── OpenClaw_自動売買_調査レポート.md        # 戦略調査
├── openclaw_research_and_base_logic.md    # 技術調査メモ
├── openclaw_consultation_prompt.txt       # 相談用プロンプト
└── openclaw_trading_task.md               # タスク管理
```

## フェーズ計画

| フェーズ | 時期 | やること | 状態 |
|---------|------|---------|------|
| 1. 通知bot | 3-4月 | BTC価格監視 → Discord通知 | bot.py実装済み。Bot Token設定待ち |
| 2. ペーパートレード | 5-6月 | 仮想売買 → 結果を記録して検証 | 未着手 |
| 3. 少額実運用 | 代表承認後 | 日次損失上限2%、月次上限10% | 未着手 |

## 次にやること

1. Discord Developer PortalでBotを作成してトークンを取得（代表アクション）
2. `.env` にトークンとチャンネルIDを設定
3. `python bot.py` で起動して動作確認
4. Mac mini M4で常時稼働テスト

## セキュリティ

- API認証情報（Botトークン等）は `.env` に格納し、`.gitignore` でGit管理から除外済み
- Bybit公開APIは認証不要（読み取り専用、売買機能なし）
- リアルマネーの投入は代表の承認が必須
- 詳細は `docs/security.md` を参照
