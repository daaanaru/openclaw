# OpenClaw 導入手順（初心者向け詳細版）

AI工場プロジェクトで使用するAIエージェント基盤。Discord連携により各家老（右筆・軍師・御庭番）が将軍・足軽と通信する。

> [!NOTE]
> **OpenClaw とは？**
> AIエージェント（Claude等）を Discord の Bot として動かすためのツールです。
> これを Mac mini にインストールすると、Discord に投稿されたメッセージに AI が自動で反応したり、定期的にレポートを投稿したりできるようになります。

---

## 前提条件

| 必要なもの | 説明 |
|------------|------|
| **Node.js v22以上** | JavaScript の実行環境。OpenClaw の土台。下の手順でインストールします |
| **macOS** | Mac mini M4 で使用 |
| **メモリ 8GB以上** | Mac mini 16GB なので問題なし |
| **ストレージ 20GB以上** | SSD の空き容量 |

---

## 1. Node.js のインストール（まだ入れていない場合）

> [!NOTE]
> **Node.js とは？**
> JavaScript というプログラミング言語を Mac 上で動かすための基盤ソフトウェアです。OpenClaw は Node.js で動いています。

### 1.1 Node.js が入っているか確認

ターミナルを開いて以下を入力（ターミナルは `アプリケーション > ユーティリティ > ターミナル` にあります）：

```bash
node --version
```

- `v22.x.x` 以上が表示されたら → **次のステップ2へ**
- `command not found` や `v18.x.x` など古いバージョンが出たら → 1.2 へ

### 1.2 Node.js をインストール

```bash
# Homebrew がインストール済みの場合
brew install node

# Homebrew が入っていない場合は、まず Homebrew を入れる
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install node
```

> [!TIP]
> **Homebrew とは？**
> Mac にソフトウェアを簡単にインストールするためのツールです（App Store のコマンドライン版のようなもの）。

インストール後、もう一度確認：

```bash
node --version   # v22.x.x 以上ならOK
npm --version    # 数字が表示されればOK
```

> [!NOTE]
> **npm とは？**
> Node.js のパッケージ（拡張機能）を管理するツールです。Node.js をインストールすると一緒に入ります。

---

## 2. OpenClaw のインストール

### 方法A：ワンライナー（推奨・簡単）

ターミナルに以下を貼り付けて Enter：

```bash
curl -fsSL https://openclaw.ai/install.sh | bash
```

**何が起こるか**: インストールスクリプトが自動で Node.js のバージョン確認、依存ライブラリのダウンロード、OpenClaw 本体のインストールを全部やってくれます。

完了すると「Installation complete!」のようなメッセージが出ます。

### 方法B：npm でインストール（方法Aがうまくいかない場合）

```bash
npm install -g openclaw@latest
```

> [!NOTE]
> `npm install -g` は「このツールをシステム全体で使えるようにインストールする」という意味です。

### インストール確認

```bash
openclaw --version
```

バージョン番号が表示されれば成功です。

---

## 3. 初期設定ウィザード（対話式セットアップ）

以下のコマンドを実行すると、質問形式で設定が始まります：

```bash
openclaw onboard --install-daemon
```

> [!NOTE]
> **デーモン（daemon）とは？**
> Mac を起動したときに自動で裏側で動き続けるプログラムのことです。`--install-daemon` をつけると、Mac を再起動しても OpenClaw が自動で立ち上がります（24時間稼働に必須）。

### ウィザードで聞かれること（順番に答えていく）

#### ① チャットプラットフォームの選択

```
Which chat platform? > Discord
```

**Discord** を選択してください。Bot トークンの入力を求められます（**ステップ5で作成**するので、先にステップ5を済ませてからここに戻ってもOK）。

#### ② AIモデルの認証

**Google Gemini（無料枠あり・推奨）** または **Anthropic (Claude)** を選択します。

**【選択肢A: Google Gemini API の取得手順】**（無料・安全・簡単）

1. ブラウザで **[Google AI Studio](https://aistudio.google.com/)** にアクセス
2. **AI用 Google アカウント**（`yuhitsu-ai@gmail.com`）でログイン
3. 画面左上の **「Get API key」** をクリック
4. **「Create API key」** をクリック（または「Create API key in new project」）
5. 表示されたキー（`AIza...` で始まる文字列）をコピー
   > [!TIP]
   > このキーをウィザードに入力します。
   > **無料枠**（Pay-as-you-go 設定なし）の範囲内なら課金されません。

**【選択肢B: Anthropic (Claude) API の取得手順】**（有料・高性能）

1. [Anthropic Console](https://console.anthropic.com/) にアクセス
2. アカウント作成・クレジットカード登録（$5〜チャージ）
3. `API Keys` → `Create Key`
4. `sk-ant-...` で始まるキーをコピー

#### ③ ゲートウェイの設定

```
Gateway mode? > Local
```

**Local（ローカル）** を選択。Mac mini 内で完結するので、これでOKです。

### 設定ファイルの保存場所

設定は以下に自動保存されます（普段は触る必要なし）：

| ファイル | 場所 | 内容 |
|----------|------|------|
| メイン設定 | `~/.openclaw/` | OpenClaw 全体の設定フォルダ |
| 認証プロファイル | `~/.openclaw/agents/*/agent/auth-profiles.json` | AIモデルの認証情報 |
| OAuth認証情報 | `~/.openclaw/credentials/oauth.json` | OAuth で取得したトークン |

> [!TIP]
> **`~` とは？** ホームフォルダ（`/Users/yourname/`）を表す省略記号です。
> Finder では `Cmd + Shift + .` を押すと `.openclaw` のような隠しフォルダが見えるようになります。

> [!TIP]
> **ヘッドレス（モニターなし）で運用する場合のコツ**:
> Claude Code がインストール済みなら、`claude setup-token` で既存認証を再利用できます。
> ブラウザが必要な OAuth 認証は、MBA（将軍）など画面のあるマシンで完了してから `oauth.json` を Mac mini にコピーしてください。

---

## 4. ゲートウェイの起動と動作確認

> [!NOTE]
> **ゲートウェイとは？**
> OpenClaw の「司令塔」です。Discord からのメッセージを受け取り、AI に渡し、返答を Discord に送り返す中継地点です。

### 4.1 起動状態の確認

```bash
openclaw gateway status
```

- `running` と表示されれば → 正常動作中。何もしなくてOK
- `stopped` と表示されたら → 4.2 で手動起動

### 4.2 手動で起動する場合

```bash
openclaw gateway --port 18789
```

### 4.3 Web ダッシュボードで確認

ブラウザで以下を開くと、管理画面が見えます：

**http://127.0.0.1:18789/**

> [!NOTE]
> `127.0.0.1` は「この Mac 自身」を意味するアドレスです。外部からはアクセスできないので安全です。

### 4.4 ヘルスチェック

以下のコマンドで OpenClaw 全体が正常か確認：

```bash
openclaw status    # 各コンポーネントの状態表示
openclaw health    # 詳細なヘルスチェック
```

---

## 5. Discord Bot の作成と連携

> [!NOTE]
> **Discord Bot とは？**
> Discord サーバーに参加させる「自動応答するアカウント」です。OpenClaw がこの Bot を通じてメッセージを読み書きします。

### 5.1 Discord Developer Portal で Bot を作成

1. ブラウザで **[Discord Developer Portal](https://discord.com/developers/applications)** を開く
2. 右上の **「New Application」** をクリック
3. 名前を入力（例: `右筆Bot`）→ **Create**
4. 左メニューの **「Bot」** をクリック
5. **「Reset Token」** をクリック → 表示されたトークン（長い英数字の文字列）を**コピーして安全な場所に保存**

> [!CAUTION]
> **Bot トークンは絶対に他人に見せないでください。** トークンがあれば誰でもこの Bot を操作できます。GitHub に公開したり、Discord チャットに貼らないこと。

### 5.2 Bot に権限を付与

同じ画面で以下を設定：

1. 「Bot」ページで **Privileged Gateway Intents** を全てオン：
   - `PRESENCE INTENT`
   - `SERVER MEMBERS INTENT`
   - `MESSAGE CONTENT INTENT` ← **これが特に重要**（メッセージを読むため）
2. **Save Changes** をクリック

### 5.3 Bot をサーバーに招待

1. 左メニューの **「OAuth2」** をクリック
2. **「URL Generator」** をクリック
3. **SCOPES** で `bot` にチェック
4. **BOT PERMISSIONS** で以下にチェック：
   - `Send Messages`（メッセージ送信）
   - `Read Message History`（メッセージ履歴の閲覧）
   - `View Channels`（チャンネルの閲覧）
5. 画面下部に生成された **URL をコピー** → ブラウザで開く
6. AI工場の Discord サーバーを選択 → **認証**

### 5.4 OpenClaw に Bot トークンを登録

ステップ3のウィザードで既に入力済みなら不要。まだの場合：

```bash
openclaw onboard --install-daemon
```

を再実行し、Discord の項目で Bot トークンを入力してください。

### 5.5 投稿先チャンネル

AI工場プロジェクトでは以下のチャンネルを使用：

| チャンネル | 用途 | 投稿者 |
|------------|------|--------|
| **#今日の寄り合い** | 日次サマリー | 右筆 Bot |
| **#瓦版** | 週次レポート | 右筆 Bot |
| **#掲示板** | 共有・通知 | 各家老 Bot |
| **#メモ帳** | 上様のメモ | 上様（人間）→ 右筆 Bot が監視 |

---

## 6. セキュリティ設定

OpenClaw はデフォルトで、知らない人からのDM（ダイレクトメッセージ）には反応しません。安全のため、以下を確認：

### 6.1 ペアリングの管理

```bash
# 現在承認されているユーザーの一覧
openclaw pairing list discord

# 新しいユーザーを承認（codeはペアリング時に表示される数字）
openclaw pairing approve discord <code>
```

> [!IMPORTANT]
> 知らないペアリングコードは**絶対に承認しない**でください。

**詳細なハッキング防止策**は [OpenClaw ハッキング防止策](../security/openclaw-hacking-prevention.md) を参照。

---

## 7. 各家老での利用

| 役職 | 手順書 | OpenClaw の役割 |
|------|--------|-----------------|
| 右筆 | [macmini-16gb.md](./macmini-16gb.md) | 表右筆（文斎Bot）+ 奥右筆（鳳山Bot）の二人体制 |
| 軍師 | （未購入） | 分析・提案の自動化 |
| 御庭番 | [mbp2016.md](./mbp2016.md) | 株・検証の通知 |

---

## 8. デュアルエージェント構成（右筆専用）

> [!NOTE]
> **なぜ2つ運用するの？**
> AI には「無料だけど性能が普通」のローカルモデルと「有料だけど高性能」のクラウドモデルがあります。
> **毎日の定型業務はローカル（無料）で、重要な仕事だけクラウド（有料）で** やることで、品質とコストを両立します。

### 8.1 全体の仕組み

```
┌─────────── Mac mini 16GB ───────────┐
│                                      │
│  OpenClaw（エージェント管理基盤）      │
│    ├── エージェント①: 文斎            │
│    │     └── AI: Ollama (qwen2.5:7b)│
│    │         → Mac 内で動作（無料）    │
│    │                                  │
│    └── エージェント②: 鳳山            │
│          └── AI: Claude API          │
│              → インターネット経由（課金）│
│                                      │
└──────────────┬───────────────────────┘
               │
        Discord サーバー
     ┌─────────┴─────────┐
  文斎Bot              鳳山Bot
 （日常業務）         （重要案件）
```

**ポイント**: Mac mini は1台。その中で OpenClaw が2つのエージェントを同時に管理し、それぞれが別の Discord Bot として動きます。

### 8.2 セットアップ手順

> [!WARNING]
> **Tool Calling 対応モデルが必須です。** `gemma2:9b` は Tool Calling 非対応のため OpenClaw では使用できません。**`qwen2.5:7b`** を推奨します。

#### ステップ①: Discord Bot を2つ作る

[ステップ5](#5-discord-bot-の作成と連携) を **2回** 実行し、2つの Bot を作成します：

| | 1つ目 | 2つ目 |
|--|-------|-------|
| **Application名** | `文斎` | `鳳山` |
| **Bot トークン** | 別々に取得 | 別々に取得 |
| **権限** | 同じ（Send Messages, Read History, View Channels） | 同じ |

2つとも AI工場 Discord サーバーに招待してください。

#### ステップ②: OpenClaw でエージェントを登録（v2026.2.19-2 対応）

**1つ目: 文斎（Ollama）**

```bash
# エージェント「main」を作成
openclaw agents add main
```

ウィザードでの入力：
- **Workspace directory**: デフォルトのまま Enter
- **Model/auth provider**: `Custom Provider` を選択
- **Channel**: `Discord (Bot API)` を選択 → 文斎Bot のトークンを入力

ウィザード完了後、**以下の設定ファイルを手動で作成・編集します**：

```bash
# auth-profiles.json（認証情報）を作成
cat > ~/.openclaw/agents/main/agent/auth-profiles.json << 'EOF'
{
  "ollama": {
    "apiKey": "ollama",
    "baseUrl": "http://127.0.0.1:11434"
  }
}
EOF

# auth.json（デフォルトモデル指定）を作成
echo '{"defaultProvider":"ollama","defaultModel":"qwen2.5:7b"}' > ~/.openclaw/agents/main/agent/auth.json
```

> [!IMPORTANT]
> `models.json` にモデルが正しく設定されているか確認：
> ```bash
> cat ~/.openclaw/agents/main/agent/models.json | grep -o '"id":"[^"]*"'
> # → "id":"qwen2.5:7b" と表示されればOK
> ```
> モデル名を一括変更する場合:
> ```bash
> sed -i.bak 's/gemma2:9b/qwen2.5:7b/g' ~/.openclaw/openclaw.json
> sed -i.bak 's/gemma2:9b/qwen2.5:7b/g' ~/.openclaw/agents/main/agent/models.json
> sed -i.bak 's/gemma2:9b/qwen2.5:7b/g' ~/.openclaw/agents/main/sessions/sessions.json
> ```

**2つ目: 鳳山（Claude API）** ← TODO

```bash
# 鳳山エージェントを追加
openclaw agents add houzan
```

ウィザードでの入力：
- **Model/auth provider**: `Anthropic` を選択 → Claude API キーを入力
- **Channel**: `Discord (Bot API)` を選択 → 鳳山Bot のトークンを入力

#### ステップ③: Gateway の起動

```bash
# 環境変数をセットして起動（Ollama はダミーキーが必要）
OLLAMA_API_KEY=ollama openclaw gateway --port 18789
```

起動ログで確認：
- `[gateway] agent model: ollama/qwen2.5:7b` → ✅ モデルが正しく設定されている
- `[discord] logged in to discord as ...` → ✅ Discord 接続成功

#### ステップ④: ペアリング承認

Discord で Bot に初めて話しかけると、ペアリングコードが表示されます。

```bash
openclaw pairing approve discord <表示されたコード>
```

承認後、再度メッセージを送れば AI が応答します。

### 8.3 タスク振り分けルール

| タスク | 担当 | 理由 |
|--------|------|------|
| #今日の寄り合い（日次レポート） | **文斎**（Ollama） | 定型フォーマット。毎日自動実行 |
| #メモ帳 の監視・分類 | **文斎**（Ollama） | 単純な分類・タグ付け |
| 議事録の要約 | **文斎**（Ollama） | テキスト要約は得意 |
| カレンダー登録 | **文斎**（Ollama） | API呼び出しの判断のみ |
| #瓦版（週次レポート） | **鳳山**（Claude） | 推敲・構成力が必要 |
| note・X の原稿作成 | **鳳山**（Claude） | 文体調整が必要 |
| API 戦略分析 | **鳳山**（Claude） | 複雑な分析・提案 |
| 将軍から `@鳳山` で指名 | **鳳山**（Claude） | 明示的な指名 |

### 8.4 コスト試算

| 項目 | 月額 |
|------|------|
| 文斎（Ollama） | **¥0** |
| 鳳山（Claude API） | 週2〜3回の重要タスクで **¥500〜1,200** |
| **合計** | **月¥500〜1,200** |

エージェント定義の詳細は [agents/yuuhitsu/AGENTS.md](../../agents/yuuhitsu/AGENTS.md) を参照。

## トラブルシューティング

| 症状 | 対処法 |
|------|--------|
| `openclaw: command not found` | Node.js が正しくインストールされていない。ターミナルを閉じて開き直してから `node --version` を確認 |
| ウィザードで Discord トークンを聞かれるが持っていない | 先にステップ5 の Discord Bot 作成を済ませてください |
| ゲートウェイが `stopped` のまま | `OLLAMA_API_KEY=ollama openclaw gateway --port 18789` で手動起動を試す |
| `Gateway start blocked: set gateway.mode` | `openclaw config set gateway.mode local` を実行してから再起動 |
| Bot がサーバーに参加しているのに反応しない | `MESSAGE CONTENT INTENT` がオンになっているか確認（ステップ 5.2） |
| Bot 招待時にサーバーが選択肢に出ない | 招待先のサーバーで自分に **Manage Server（サーバー管理）** 権限があるか確認 |
| `No API key found for provider "ollama"` | `OLLAMA_API_KEY=ollama` 環境変数をセットして Gateway を起動。または `auth-profiles.json` を作成（ステップ②参照） |
| `does not support tools` | そのモデルは Tool Calling 非対応。`qwen2.5:7b` 等の対応モデルに切り替え（セクション 4.4 参照） |
| `agent model:` が古いモデル名のまま | `grep -r "古いモデル名" ~/.openclaw/` で全ファイルを検索し、`sed` で一括置換 |
| Ollama に接続できない | `curl http://localhost:11434/api/tags` で確認。応答がなければ `ollama serve` で起動 |
| OAuth 認証でブラウザが開かない（モニターなし） | MBA 等で認証を済ませ、`~/.openclaw/credentials/oauth.json` を Mac mini にコピー |

---

## 参考

- [OpenClaw 公式ガイド](https://open-claw.me/ja/guide/getting-started)
- [Discord チャンネル設定](https://docs.openclaw.ai/channels/discord)
- [OpenClaw FAQ](https://docs.openclaw.ai/start/faq)
