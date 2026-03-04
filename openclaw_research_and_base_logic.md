# OpenClawと自動売買の基礎調査・ロジック骨格レポート

## 1. OpenClawの概要と特徴
OpenClawは、AIエージェントによる自動化（特にブラウザ操作やAPI連携）を支援するフレームワークです。
- **自律的動作**: LLMが判断を下し、必要なツール（API、ブラウザ）を叩く。
- **Discord連携**: 異常時や約定時の通知をDiscordに飛ばすことが容易。
- **モデルの柔軟性**: Claude 3.5 Sonnet等の強力なモデルから、ローカルLLM（Ollama）まで切り替えて使用可能。

## 2. 自動売買システムの実装イメージ（Python）

### システム構成例
1. **データ取得層**: 仮想通貨取引所（CCXT等）やFX業者から価格データを取得。
2. **判断層（判断AI）**:
   - Claude Code: 複雑なテクニカル分析や週次戦略の立案。
   - ローカルLLM: 秒単位・分単位の単純なシグナル監視（一次フィルター）。
3. **実行層**: OpenClawまたは直書きのPythonスクリプトによる注文。
4. **通知層**: Discordへのステータス報告。

### ロジック骨格（Python例）
```python
import ccxt
import pandas as pd

def check_strategy(df):
    # 例：短期移動平均線(MA5)が長期移動平均線(MA20)を上抜けたら買い
    short_ma = df['close'].rolling(5).mean().iloc[-1]
    long_ma = df['close'].rolling(20).mean().iloc[-1]
    
    if short_ma > long_ma:
        return "BUY"
    elif short_ma < long_ma:
        return "SELL"
    return "HOLD"

# メインループ
def main():
    exchange = ccxt.binance()
    # 1. データの取得
    ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='1h', limit=100)
    df = pd.DataFrame(ohlcv, columns=['time', 'open', 'high', 'low', 'close', 'vol'])
    
    # 2. ロジック判定（ここにAIによる判断を介在させることも可能）
    signal = check_strategy(df)
    
    # 3. 実行およびOpenClawへのブリッジ
    if signal == "BUY":
        print("買いシグナル：OpenClawへ通知または注文実行")
        # ここでDiscord通知やOpenClawのエージェント起動
```

## 3. 次のステップ
- **ペーパートレード環境の構築**: APIキー（Read Only）を取得し、実際にデータが取れることを確認。
- **ローカルLLMとの連携テスト**: 判定ロジックの一部をOllamaに投げ、その判断結果をDiscordに飛ばすテストを行う。
