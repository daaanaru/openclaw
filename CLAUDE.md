# openclaw — Discord bot + 投資通知システム

> OpenClawを使ったDiscord通知bot。投資の入り口かつ、AIエージェント自律化の実験場。

---

## 現在地

- セットアップ手順書完成（docs/setup-guide.md）
- セキュリティ対策書完成（docs/security.md）
- 投資戦略3案の調査完了（調査レポート + 初期投資手法v1）
- 以前Discord botとローカルLLMを動かす段階まで進んだ経験あり
- **BTC価格アラートbot（bot.py）実装済み・Bybit API動作確認済み**

## 山頂（3月末）

- Discord botが起動してBTC価格アラートをDiscordに送れる状態

## 次の一歩

1. ~~最小限のDiscord bot実装~~ → 完了（bot.py + Bybit API動作確認済み）
2. **Discord Bot Token取得 + .env設定 → 実際にBot起動**（代表アクション）
3. Mac mini M4で常時稼働テスト
4. Ollama連携は後回し（まず通知が動くことを優先）

---

## フェーズ計画

```
フェーズ1: 通知bot（3-4月） ← 今ここ
  BTC価格を監視 → 条件合致 → Discord通知
フェーズ2: ペーパートレード（5-6月）
  FinRobot連携 → 仮想売買 → 結果記録
フェーズ3: 少額実運用（代表承認後）
  日次損失上限2% → 月次上限10%
```

## リスク管理

- リアルマネー投入は代表の明示的承認が必須
- API認証情報は.envに格納（gitignore済み）
- 本番移行前に必ずペーパートレード期間を設ける

## ファイル構成

- `bot.py` — BTC価格アラートDiscord Bot（メインコード）
- `requirements.txt` — Pythonパッケージ一覧
- `.env.example` — 環境変数テンプレート（.envにコピーして値を設定）
- `.gitignore` — Git除外設定（.env等）
- `OpenClaw_初期投資手法_v1.md` — 3フェーズ計画
- `OpenClaw_自動売買_調査レポート.md` — 戦略調査結果
- `openclaw_research_and_base_logic.md` — 技術基盤メモ
- `docs/setup-guide.md` — セットアップ手順
- `docs/security.md` — セキュリティ対策

## Botの起動方法

```bash
cd 10_プロジェクト/openclaw/
cp .env.example .env          # テンプレートをコピー
# .env を編集してDISCORD_BOT_TOKEN等を設定
pip install -r requirements.txt
python bot.py
```
