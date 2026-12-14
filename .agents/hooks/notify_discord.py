#!/usr/bin/env python3
"""Antigravity lifecycle hook script to send Discord notifications for this workspace."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

HOOK_DIR = Path(__file__).resolve().parent
WEBHOOK_FILE = HOOK_DIR / "discord_webhook.local.txt"


def load_webhook_url() -> str:
    """Load Discord webhook URL from env var or local ignored file."""
    env_url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if env_url.startswith("https://"):
        return env_url

    if WEBHOOK_FILE.exists():
        for raw_line in WEBHOOK_FILE.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw_line.strip()
            if line and not line.startswith("#") and line.startswith("https://"):
                return line
    return ""


def truncate(text: str, limit: int = 300) -> str:
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def send_discord_embed(webhook_url: str, title: str, description: str, color: int, fields: list[dict]) -> None:
    payload = {
        "username": "Antigravity Notify",
        "embeds": [
            {
                "title": title,
                "description": description,
                "color": color,
                "fields": fields,
            }
        ],
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "AntigravityHook/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=7) as resp:
        resp.read()


def extract_project_name(payload: dict) -> str:
    workspaces = payload.get("workspacePaths") or []
    if workspaces:
        return Path(workspaces[0]).name
    cwd = payload.get("cwd") or ""
    if cwd:
        return Path(cwd).name
    return "Workspace"


def handle_hook(payload: dict, webhook_url: str) -> dict:
    event = payload.get("hookEventName", "")
    project = extract_project_name(payload)
    last_input = truncate(payload.get("lastUserInput") or "(無)", 250)

    if event == "PreToolUse":
        tool_call = payload.get("toolCall") or {}
        args = tool_call.get("args") or {}
        questions = args.get("questions") or []
        q_texts = [q.get("question", "") for q in questions if isinstance(q, dict) and q.get("question")]
        q_summary = truncate("\n".join(f"• {q}" for q in q_texts) or "請回到 Antigravity 選擇確認項目", 400)

        if webhook_url:
            fields = [
                {"name": "專案", "value": f"`{project}`", "inline": True},
                {"name": "狀態", "value": "等待選項確認", "inline": True},
                {"name": "待確認問題", "value": q_summary, "inline": False},
                {"name": "你的指令", "value": last_input, "inline": False},
            ]
            send_discord_embed(
                webhook_url=webhook_url,
                title="❓ Antigravity 需要你的確認",
                description="Agent 提出了選項問題，正在等待你回應。",
                color=0xF1C40F,
                fields=fields,
            )
        return {"decision": "allow"}

    # Default / Stop event
    reason = payload.get("terminationReason", "NO_TOOL_CALL")
    if reason == "USER_CANCELED":
        return {"decision": "stop"}

    fully_idle = payload.get("fullyIdle", True)
    error_text = truncate(payload.get("error") or "", 300)

    if reason == "NO_TOOL_CALL":
        if fully_idle:
            title = "✅ Antigravity 執行完成 / 等待確認"
            desc = "本輪任務已完成，或已回覆訊息等待你下一步確認。"
            color = 0x2ECC71
            status_label = "已完成 / 等待回覆"
        else:
            title = "⏳ Antigravity 暫停（背景任務執行中）"
            desc = "目前回合已暫停，正在等待背景任務完成通知。"
            color = 0x3498DB
            status_label = "背景執行中"
    elif reason == "ERROR":
        title = "❌ Antigravity 執行發生錯誤"
        desc = "執行過程中發生錯誤並已停止，請檢查畫面。"
        color = 0xE74C3C
        status_label = f"錯誤 ({reason})"
    else:
        title = f"⚠️ Antigravity 已停止 ({reason})"
        desc = "已達執行上限或因其他原因停止，請回到畫面確認。"
        color = 0xE67E22
        status_label = reason

    if webhook_url:
        fields = [
            {"name": "專案", "value": f"`{project}`", "inline": True},
            {"name": "狀態", "value": status_label, "inline": True},
            {"name": "你的指令", "value": last_input, "inline": False},
        ]
        if error_text:
            fields.append({"name": "錯誤訊息", "value": f"```\n{error_text}\n```", "inline": False})
        send_discord_embed(
            webhook_url=webhook_url,
            title=title,
            description=desc,
            color=color,
            fields=fields,
        )

    return {"decision": "stop"}


def run_test() -> int:
    webhook_url = load_webhook_url()
    if not webhook_url:
        print(f"尚未設定 Discord Webhook URL！請編輯：\n  {WEBHOOK_FILE}", file=sys.stderr)
        return 1
    try:
        send_discord_embed(
            webhook_url=webhook_url,
            title="🔔 Antigravity Discord 通知測試成功",
            description="目前專案的 Lifecycle Hook 已成功連線至 Discord！",
            color=0x5865F2,
            fields=[
                {"name": "專案", "value": f"`{HOOK_DIR.parent.parent.name}`", "inline": True},
                {"name": "觸發時機", "value": "執行完成 / 提問確認 / 發生錯誤", "inline": True},
            ],
        )
        print("✅ 測試通知已發送至 Discord！請檢查手機通知。")
        return 0
    except urllib.error.HTTPError as exc:
        print(f"❌ 發送失敗 (HTTP {exc.code}): {exc.reason}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"❌ 發送失敗: {exc}", file=sys.stderr)
        return 1


def main() -> None:
    if "--test" in sys.argv:
        sys.exit(run_test())

    raw_stdin = sys.stdin.buffer.read().decode("utf-8", errors="replace").strip()
    payload = {}
    if raw_stdin:
        try:
            payload = json.loads(raw_stdin)
        except Exception:
            payload = {}

    event = payload.get("hookEventName", "Stop")
    fallback = {"decision": "allow"} if event == "PreToolUse" else {"decision": "stop"}

    try:
        webhook_url = load_webhook_url()
        result = handle_hook(payload, webhook_url)
    except Exception:
        result = fallback

    sys.stdout.write(json.dumps(result))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
