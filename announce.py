# -*- coding: utf-8 -*-
"""Разове оголошення від бота в групу (привітання, важлива новина тощо).

Запуск: Actions → «Оголошення в групу» → Run workflow, вставити текст.
Текст — HTML Telegram (<b>, <i>, <a href="...">). Нового рядка в полі GitHub
не зробити, тому пишіть \\n там, де потрібен перенос рядка.
З галочкою «test» повідомлення йде в особисті (TEST_CHAT_ID), а не в групу.
"""

import os
import sys

import requests


def main() -> None:
    test = "--test" in sys.argv
    token = os.environ["TG_BOT_TOKEN"]
    chat_id = os.environ["TEST_CHAT_ID" if test else "TG_CHAT_ID"]
    text = (os.environ.get("ANNOUNCE_TEXT") or "").replace("\\n", "\n").strip()
    if not text:
        sys.exit("ANNOUNCE_TEXT is empty: nothing to send.")
    r = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "HTML",
            "link_preview_options": {"is_disabled": True},
            # Без звуку (вночі тощо): ANNOUNCE_SILENT=true
            "disable_notification": os.environ.get("ANNOUNCE_SILENT", "").lower() == "true",
        },
        timeout=30,
    )
    if not r.ok:
        sys.exit(f"Telegram error {r.status_code}: {r.text}")
    print(f"Announcement sent ({'test' if test else 'group'}).")


if __name__ == "__main__":
    main()
