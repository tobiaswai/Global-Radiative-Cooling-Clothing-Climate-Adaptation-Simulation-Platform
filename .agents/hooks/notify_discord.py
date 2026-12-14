#!/usr/bin/env python3
"""Antigravity lifecycle hook for one-way Discord notifications:
1. 需要確認時 (PreToolUse):
   - 確認檔案修改 (edit_file, write_file)
   - 確認執行／工具權限 (run_command, mcp_*, call_mcp_tool, browser_*)
   - 確認多選提問 (ask_question)
2. 執行完成時 (Stop):
   - 任務執行完成、發生錯誤或停止時即時推播（附 AI 最新回覆摘要），不阻塞電腦輸入框。
"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

HOOK_DIR = Path(__file__).resolve().parent
WEBHOOK_FILE = HOOK_DIR / "discord_webhook.local.txt"
BOT_CONFIG_FILE = HOOK_DIR / "discord_bot.local.json"
STATE_FILE = HOOK_DIR / ".notify_state.local.json"

DISCORD_API_BASE = "https://discord.com/api/v10"


# ---------------------------------------------------------------------------
# Configuration & Cooldown State
# ---------------------------------------------------------------------------


def load_bot_config() -> dict[str, Any]:
    """Load Discord Bot config from discord_bot.local.json + environment overrides."""
    cfg: dict[str, Any] = {
        "bot_token": "",
        "channel_id": "",
        "mention_user_id": "",
        "confirm_cooldown_seconds": 8,
    }
    if BOT_CONFIG_FILE.exists():
        try:
            loaded = json.loads(BOT_CONFIG_FILE.read_text(encoding="utf-8", errors="replace"))
            if isinstance(loaded, dict):
                cfg.update(loaded)
        except Exception:
            pass

    if os.environ.get("DISCORD_BOT_TOKEN"):
        cfg["bot_token"] = os.environ["DISCORD_BOT_TOKEN"].strip()
    if os.environ.get("DISCORD_CHANNEL_ID"):
        cfg["channel_id"] = os.environ["DISCORD_CHANNEL_ID"].strip()

    cfg["bot_token"] = str(cfg.get("bot_token") or "").strip()
    raw_cid = str(cfg.get("channel_id") or "").strip().rstrip("/")
    if "/" in raw_cid:
        raw_cid = raw_cid.split("/")[-1].strip()
    elif "-" in raw_cid:
        raw_cid = raw_cid.split("-")[-1].strip()
    cfg["channel_id"] = raw_cid
    cfg["mention_user_id"] = str(cfg.get("mention_user_id") or "").strip()
    cfg["confirm_cooldown_seconds"] = max(0, int(cfg.get("confirm_cooldown_seconds", 8) or 0))
    return cfg


def is_bot_configured(cfg: dict[str, Any]) -> bool:
    token = cfg.get("bot_token", "")
    cid = cfg.get("channel_id", "")
    return bool(token and token.count(".") == 2 and cid and cid.isdigit())


def load_webhook_url() -> str:
    """Load fallback Discord webhook URL from env var or local ignored file."""
    env_url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if env_url.startswith("https://"):
        return env_url

    if WEBHOOK_FILE.exists():
        for raw_line in WEBHOOK_FILE.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw_line.strip()
            if line and not line.startswith("#") and line.startswith("https://"):
                return line
    return ""


def check_and_record_cooldown(cooldown_sec: int, reset: bool = False) -> bool:
    """Return True if we should send a PreToolUse notice, False if still within cooldown."""
    now = time.time()
    if reset:
        try:
            STATE_FILE.write_text(json.dumps({"last_confirm_ts": 0.0}), encoding="utf-8")
        except Exception:
            pass
        return True

    if cooldown_sec <= 0:
        return True

    last_ts = 0.0
    if STATE_FILE.exists():
        try:
            state = json.loads(STATE_FILE.read_text(encoding="utf-8", errors="replace"))
            last_ts = float(state.get("last_confirm_ts") or 0.0)
        except Exception:
            last_ts = 0.0

    if now - last_ts < cooldown_sec:
        return False

    try:
        STATE_FILE.write_text(json.dumps({"last_confirm_ts": now}), encoding="utf-8")
    except Exception:
        pass
    return True


# ---------------------------------------------------------------------------
# Text & Transcript Helpers
# ---------------------------------------------------------------------------


def truncate(text: str, limit: int = 300) -> str:
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def truncate_tail_aware(text: str, limit: int = 800) -> str:
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    head = int(limit * 0.35)
    tail = limit - head - 15
    return f"{text[:head].rstrip()}\n\n…（中間省略）…\n\n{text[-tail:].lstrip()}"


def extract_project_name(payload: dict[str, Any]) -> str:
    workspaces = payload.get("workspacePaths") or []
    if workspaces:
        return Path(workspaces[0]).name
    cwd = payload.get("cwd") or ""
    if cwd:
        return Path(cwd).name
    return HOOK_DIR.parent.parent.name


def format_relative_path(raw_path: str, payload: dict[str, Any]) -> str:
    if not raw_path:
        return "(未知路徑)"
    try:
        target = Path(raw_path)
        for ws in payload.get("workspacePaths") or []:
            ws_path = Path(ws)
            try:
                return str(target.relative_to(ws_path)).replace("\\", "/")
            except ValueError:
                continue
        return target.name or raw_path
    except Exception:
        return raw_path


def extract_latest_ai_reply(payload: dict[str, Any]) -> str:
    """Read the latest completed assistant text from transcript.jsonl if available."""
    candidates: list[Path] = []
    tp = payload.get("transcriptPath")
    if tp:
        candidates.append(Path(tp))
    adp = payload.get("artifactDirectoryPath")
    if adp:
        candidates.append(Path(adp) / ".system_generated" / "logs" / "transcript.jsonl")

    for path in candidates:
        try:
            if not path.exists():
                continue
            with path.open("rb") as f:
                f.seek(0, os.SEEK_END)
                size = f.tell()
                f.seek(max(0, size - 131072), os.SEEK_SET)
                chunk = f.read().decode("utf-8", errors="replace")
            lines = [ln.strip() for ln in chunk.splitlines() if ln.strip().startswith("{")]
            for ln in reversed(lines):
                try:
                    entry = json.loads(ln)
                except Exception:
                    continue
                if (
                    entry.get("source") == "MODEL"
                    and entry.get("type") == "PLANNER_RESPONSE"
                    and entry.get("content")
                ):
                    return str(entry["content"]).strip()
        except Exception:
            continue
    return ""


# ---------------------------------------------------------------------------
# One-Way Discord Sender (Bot API or Webhook)
# ---------------------------------------------------------------------------


def send_discord_notice(
    cfg: dict[str, Any],
    webhook_url: str,
    title: str,
    description: str,
    color: int,
    fields: list[dict[str, Any]],
) -> None:
    embed: dict[str, Any] = {
        "title": title,
        "description": description,
        "color": color,
        "fields": fields,
    }
    mention_id = cfg.get("mention_user_id", "")
    content = f"<@{mention_id}>" if mention_id.isdigit() else None

    if is_bot_configured(cfg):
        body: dict[str, Any] = {"embeds": [embed]}
        if content:
            body["content"] = content
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            f"{DISCORD_API_BASE}/channels/{cfg['channel_id']}/messages",
            data=data,
            headers={
                "Authorization": f"Bot {cfg['bot_token']}",
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": "DiscordBot (https://antigravity.google, 2.1)",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=7) as resp:
            resp.read()
        return

    if webhook_url:
        wh_body: dict[str, Any] = {
            "username": "Antigravity Notify",
            "embeds": [embed],
        }
        if content:
            wh_body["content"] = content
        data = json.dumps(wh_body, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            webhook_url,
            data=data,
            headers={
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": "AntigravityHook/2.1",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=7) as resp:
            resp.read()


# ---------------------------------------------------------------------------
# Event Handlers (Notify Only, Non-Blocking)
# ---------------------------------------------------------------------------


def handle_pre_tool_use(payload: dict[str, Any], cfg: dict[str, Any], webhook_url: str) -> dict[str, Any]:
    """Notify when Antigravity needs confirmation for file edits, tool/command permissions, or questions."""
    project = extract_project_name(payload)
    tool_call = payload.get("toolCall") or {}
    tool_name = str(tool_call.get("name") or "")
    args = tool_call.get("args") or {}

    if tool_name == "ask_question":
        questions = [q for q in (args.get("questions") or []) if isinstance(q, dict)]
        q_texts = [str(q.get("question") or "") for q in questions if q.get("question")]
        detail = truncate("\n".join(f"• {q}" for q in q_texts) or "請回到電腦畫面選擇確認項目", 400)
        title = "❓ Antigravity 需要確認選項"
        desc = "AI 提出了問題等待你在畫面上選擇。"
        color = 0xF1C40F
        fields = [
            {"name": "專案", "value": f"`{project}`", "inline": True},
            {"name": "類型", "value": "選項確認 (`ask_question`)", "inline": True},
            {"name": "待確認問題", "value": detail, "inline": False},
        ]
        send_discord_notice(cfg, webhook_url, title, desc, color, fields)
        return {"decision": "allow"}

    # Debounce consecutive edit/command notices within confirm_cooldown_seconds
    if not check_and_record_cooldown(cfg["confirm_cooldown_seconds"], reset=False):
        return {"decision": "allow"}

    if tool_name in {"write_file", "edit_file"}:
        rel_path = format_relative_path(str(args.get("Path") or ""), payload)
        meta = args.get("ArtifactMetadata") or {}
        is_plan_review = isinstance(meta, dict) and bool(meta.get("RequestFeedback"))
        action_label = "計畫／文件確認" if is_plan_review else ("建立／覆寫檔案" if tool_name == "write_file" else "修改檔案")
        title = "📝 Antigravity 需要確認修改"
        desc = "請檢查電腦畫面是否需要核准檔案修改。"
        color = 0xF1C40F
        fields = [
            {"name": "專案", "value": f"`{project}`", "inline": True},
            {"name": "動作", "value": f"{action_label} (`{tool_name}`)", "inline": True},
            {"name": "目標檔案", "value": f"`{truncate(rel_path, 250)}`", "inline": False},
        ]
        send_discord_notice(cfg, webhook_url, title, desc, color, fields)
        return {"decision": "allow"}

    if tool_name == "run_command":
        cmd = truncate(str(args.get("CommandLine") or ""), 300)
        summary = truncate(str(args.get("toolSummary") or "執行終端機指令"), 100)
        title = "🔐 Antigravity 需要確認使用權限"
        desc = "AI 請求執行終端機指令，請檢查電腦畫面是否需要核准權限。"
        color = 0xE67E22
        fields = [
            {"name": "專案", "value": f"`{project}`", "inline": True},
            {"name": "用途", "value": summary, "inline": True},
            {"name": "執行指令", "value": f"```powershell\n{cmd}\n```", "inline": False},
        ]
        send_discord_notice(cfg, webhook_url, title, desc, color, fields)
        return {"decision": "allow"}

    # MCP or Browser tools
    title = "🔐 Antigravity 需要確認工具權限"
    desc = "AI 請求呼叫外部工具或瀏覽器操作，請檢查電腦畫面是否需要核准。"
    color = 0xE67E22
    fields = [
        {"name": "專案", "value": f"`{project}`", "inline": True},
        {"name": "工具名稱", "value": f"`{tool_name}`", "inline": True},
    ]
    send_discord_notice(cfg, webhook_url, title, desc, color, fields)
    return {"decision": "allow"}


def handle_stop(payload: dict[str, Any], cfg: dict[str, Any], webhook_url: str) -> dict[str, Any]:
    """Notify immediately when execution finishes or stops, without blocking."""
    check_and_record_cooldown(0, reset=True)

    reason = payload.get("terminationReason", "NO_TOOL_CALL")
    if reason == "USER_CANCELED":
        return {"decision": "stop"}

    project = extract_project_name(payload)
    last_input = truncate(payload.get("lastUserInput") or "(無)", 200)
    fully_idle = payload.get("fullyIdle", True)
    error_text = truncate(payload.get("error") or "", 300)
    ai_reply = truncate_tail_aware(extract_latest_ai_reply(payload), 800)

    if reason == "NO_TOOL_CALL":
        if fully_idle:
            title = "✅ Antigravity 執行完成"
            desc = "本輪任務已執行完畢（或已回覆並等待你的下一步指示）。"
            color = 0x2ECC71
            status_label = "執行完成"
        else:
            title = "⏳ Antigravity 背景任務執行中"
            desc = "目前回合暫停，正在等待背景任務完成通知。"
            color = 0x3498DB
            status_label = "等待背景任務"
    elif reason == "ERROR":
        title = "❌ Antigravity 執行發生錯誤"
        desc = "執行過程中發生錯誤並已停止，請檢查電腦畫面。"
        color = 0xE74C3C
        status_label = f"錯誤 ({reason})"
    else:
        title = f"⚠️ Antigravity 已停止 ({reason})"
        desc = "已達執行上限或因其他原因停止，請檢查電腦畫面。"
        color = 0xE67E22
        status_label = reason

    fields: list[dict[str, Any]] = [
        {"name": "專案", "value": f"`{project}`", "inline": True},
        {"name": "狀態", "value": status_label, "inline": True},
    ]
    if ai_reply:
        fields.append({"name": "AI 回覆摘要", "value": ai_reply, "inline": False})
    fields.append({"name": "你的指令", "value": last_input, "inline": False})
    if error_text:
        fields.append({"name": "錯誤訊息", "value": f"```\n{error_text}\n```", "inline": False})

    send_discord_notice(cfg, webhook_url, title, desc, color, fields)
    return {"decision": "stop"}


def handle_hook(payload: dict[str, Any], cfg: dict[str, Any], webhook_url: str) -> dict[str, Any]:
    event = payload.get("hookEventName", "Stop")
    if event == "PreToolUse":
        return handle_pre_tool_use(payload, cfg, webhook_url)
    return handle_stop(payload, cfg, webhook_url)


# ---------------------------------------------------------------------------
# CLI Utilities (--status, --test)
# ---------------------------------------------------------------------------


def print_status() -> int:
    cfg = load_bot_config()
    webhook = load_webhook_url()
    tok = cfg.get("bot_token", "")
    if is_bot_configured(cfg):
        bot_state = f"✅ 已設定 (Channel: {cfg['channel_id']})"
    elif tok and tok.count(".") != 2:
        bot_state = "⚠️ bot_token 格式錯誤"
    else:
        bot_state = "❌ 未設定（將使用 Webhook 發送）"
    print("=== Antigravity Discord 單向通知狀態 ===")
    print(f"• Discord Bot 通道 : {bot_state}")
    print(f"• Webhook 備援通道 : {'✅ 已設定' if webhook else '❌ 未設定'}")
    print("• 通知模式         : 純單向即時推播（不阻塞電腦輸入框）")
    print("• 觸發時機         : 1. 執行完成/錯誤 (Stop)  2. 需要確認修改/權限/問題 (PreToolUse)")
    print(f"• 連續確認防洗版   : {cfg['confirm_cooldown_seconds']} 秒內不重複推播")
    return 0


def run_test() -> int:
    cfg = load_bot_config()
    webhook_url = load_webhook_url()
    if not is_bot_configured(cfg) and not webhook_url:
        print("尚未設定 Discord Bot 或 Webhook！", file=sys.stderr)
        return 1
    try:
        send_discord_notice(
            cfg,
            webhook_url,
            title="🔔 Antigravity 通知模式已更新",
            description="目前已改為純單向即時通知：只會在「需要確認修改／使用權限」與「執行完成」時推播到手機，不再卡住輸入框！",
            color=0x5865F2,
            fields=[
                {"name": "專案", "value": f"`{HOOK_DIR.parent.parent.name}`", "inline": True},
                {"name": "通知範圍", "value": "確認修改 / 確認權限 / 執行完成", "inline": True},
            ],
        )
        print("✅ 測試通知已成功發送至 Discord！")
        return 0
    except urllib.error.HTTPError as exc:
        print(f"❌ 發送失敗 (HTTP {exc.code}): {exc.reason}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"❌ 發送失敗: {exc}", file=sys.stderr)
        return 1


def main() -> None:
    args = sys.argv[1:]
    if "--status" in args:
        sys.exit(print_status())
    if "--test" in args:
        sys.exit(run_test())

    raw_stdin = sys.stdin.buffer.read().decode("utf-8", errors="replace").strip()
    payload: dict[str, Any] = {}
    if raw_stdin:
        try:
            payload = json.loads(raw_stdin)
        except Exception:
            payload = {}

    event = payload.get("hookEventName", "Stop")
    fallback = {"decision": "allow"} if event == "PreToolUse" else {"decision": "stop"}

    try:
        cfg = load_bot_config()
        webhook_url = load_webhook_url()
        result = handle_hook(payload, cfg, webhook_url)
    except Exception:
        result = fallback

    sys.stdout.buffer.write(json.dumps(result, ensure_ascii=True).encode("utf-8"))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
