"""
OpenClaw BTC価格アラート Discord Bot

Bybit公開APIからBTC/USDT価格を取得し、
設定した閾値を超えたらDiscordチャンネルに通知する。

使い方:
    1. .env.example を .env にコピーして値を設定
    2. pip install -r requirements.txt
    3. python bot.py
"""

import os
import asyncio
import logging
from datetime import datetime, timezone, timedelta
from typing import Optional

import discord
import requests
from dotenv import load_dotenv

# --- 設定読み込み ---
load_dotenv()

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN", "")
DISCORD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "0"))
BTC_UPPER_THRESHOLD = float(os.getenv("BTC_UPPER_THRESHOLD", "100000"))
BTC_LOWER_THRESHOLD = float(os.getenv("BTC_LOWER_THRESHOLD", "50000"))
CHECK_INTERVAL_SEC = int(os.getenv("CHECK_INTERVAL_SEC", "60"))

# Bybit v5 公開API（認証不要）
BYBIT_TICKER_URL = "https://api.bybit.com/v5/market/tickers"

# 日本時間
JST = timezone(timedelta(hours=9))

# ロガー設定
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("openclaw-bot")


def fetch_btc_price() -> Optional[float]:
    """Bybit公開APIからBTC/USDTの最終取引価格を取得する。

    Returns:
        価格（USD）。取得失敗時はNone。
    """
    try:
        resp = requests.get(
            BYBIT_TICKER_URL,
            params={"category": "spot", "symbol": "BTCUSDT"},
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()

        if data.get("retCode") != 0:
            logger.error("Bybit API error: %s", data.get("retMsg"))
            return None

        tickers = data.get("result", {}).get("list", [])
        if not tickers:
            logger.error("No ticker data returned from Bybit")
            return None

        return float(tickers[0]["lastPrice"])
    except requests.RequestException as e:
        logger.error("Price fetch failed: %s", e)
        return None
    except (KeyError, IndexError, ValueError) as e:
        logger.error("Price parse error: %s", e)
        return None


class PriceAlertBot(discord.Client):
    """BTC価格を定期チェックし、閾値超過時にDiscordへ通知するBot。"""

    def __init__(self) -> None:
        intents = discord.Intents.default()
        super().__init__(intents=intents)

        # アラートの連続送信を防ぐフラグ
        # 一度通知したら、価格が閾値内に戻るまで再通知しない
        self._upper_alerted = False
        self._lower_alerted = False

    async def setup_hook(self) -> None:
        """Bot起動時に価格チェックタスクを開始する。"""
        self.price_check_task = self.loop.create_task(self._price_check_loop())

    async def on_ready(self) -> None:
        logger.info("Bot logged in as %s (ID: %s)", self.user, self.user.id)
        logger.info(
            "Monitoring BTC/USDT: upper=$%s, lower=$%s, interval=%ss",
            f"{BTC_UPPER_THRESHOLD:,.0f}",
            f"{BTC_LOWER_THRESHOLD:,.0f}",
            CHECK_INTERVAL_SEC,
        )

    async def _price_check_loop(self) -> None:
        """定期的にBTC価格をチェックし、閾値超過時に通知する。"""
        await self.wait_until_ready()

        channel = self.get_channel(DISCORD_CHANNEL_ID)
        if channel is None:
            logger.error(
                "Channel ID %s not found. Bot may not have access.", DISCORD_CHANNEL_ID
            )
            return

        logger.info("Price check loop started. Channel: #%s", channel.name)

        while not self.is_closed():
            price = await self.loop.run_in_executor(None, fetch_btc_price)

            if price is not None:
                now = datetime.now(JST).strftime("%Y-%m-%d %H:%M:%S")
                logger.info("BTC/USDT: $%s", f"{price:,.2f}")

                # 上限アラート
                if price >= BTC_UPPER_THRESHOLD and not self._upper_alerted:
                    msg = (
                        f"**[BTC上限アラート]** ${price:,.2f}\n"
                        f"設定閾値 ${BTC_UPPER_THRESHOLD:,.0f} を超えました\n"
                        f"時刻: {now} (JST)"
                    )
                    await channel.send(msg)
                    logger.info("Upper alert sent: $%s", f"{price:,.2f}")
                    self._upper_alerted = True

                # 下限アラート
                if price <= BTC_LOWER_THRESHOLD and not self._lower_alerted:
                    msg = (
                        f"**[BTC下限アラート]** ${price:,.2f}\n"
                        f"設定閾値 ${BTC_LOWER_THRESHOLD:,.0f} を下回りました\n"
                        f"時刻: {now} (JST)"
                    )
                    await channel.send(msg)
                    logger.info("Lower alert sent: $%s", f"{price:,.2f}")
                    self._lower_alerted = True

                # 価格が閾値内に戻ったらフラグをリセット
                if price < BTC_UPPER_THRESHOLD:
                    self._upper_alerted = False
                if price > BTC_LOWER_THRESHOLD:
                    self._lower_alerted = False

            await asyncio.sleep(CHECK_INTERVAL_SEC)


def validate_config() -> bool:
    """起動前に設定値をチェックする。"""
    ok = True

    if not DISCORD_BOT_TOKEN:
        logger.error("DISCORD_BOT_TOKEN is not set. Check your .env file.")
        ok = False

    if DISCORD_CHANNEL_ID == 0:
        logger.error("DISCORD_CHANNEL_ID is not set. Check your .env file.")
        ok = False

    if BTC_UPPER_THRESHOLD <= BTC_LOWER_THRESHOLD:
        logger.error(
            "BTC_UPPER_THRESHOLD ($%s) must be greater than BTC_LOWER_THRESHOLD ($%s).",
            BTC_UPPER_THRESHOLD,
            BTC_LOWER_THRESHOLD,
        )
        ok = False

    return ok


def main() -> None:
    if not validate_config():
        logger.error("Configuration error. Bot will not start.")
        return

    logger.info("Starting OpenClaw BTC Price Alert Bot...")
    logger.info(
        "Config: upper=$%s, lower=$%s, interval=%ss, channel=%s",
        f"{BTC_UPPER_THRESHOLD:,.0f}",
        f"{BTC_LOWER_THRESHOLD:,.0f}",
        CHECK_INTERVAL_SEC,
        DISCORD_CHANNEL_ID,
    )

    bot = PriceAlertBot()
    bot.run(DISCORD_BOT_TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
