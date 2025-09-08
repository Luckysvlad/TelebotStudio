import asyncio
import importlib
from collections import defaultdict


async def _run_enter_block():
    bot = importlib.reload(importlib.import_module("bot"))

    # Prepare minimal blocks to exercise variable substitution
    bot.blocks = [
        {"id": "m1", "kind": "bot_message", "text": "Hello {{name}}!", "parent_id": ""}
    ]
    bot.by_id = {b["id"]: b for b in bot.blocks}
    bot.children = defaultdict(list)
    for b in bot.blocks:
        pid = b.get("parent_id") or ""
        bot.children[pid].append(b)
    bot.user_session = {1: {"vars": {"name": "Alice"}, "current": None}}

    class StubBot:
        def __init__(self):
            self.text = None

        async def send_message(self, uid, text, reply_markup=None):
            self.text = text

    sb = StubBot()
    await bot.enter_block(sb, None, 1, "m1")
    return sb.text


def test_placeholder_substitution():
    text = asyncio.run(_run_enter_block())
    assert text == "Hello Alice!"

