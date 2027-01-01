#!/usr/bin/env python3
"""The Wayin Receipt: One Line the Scout Reads First.

Plays the sponsor's "The Way In" game at runbynobody.com end to end with two
urllib POSTs, then writes ONLY the returned receipt text to /output/entry.txt.

Standard library only, no child processes. Always exits 0.
"""

import json
import os
import time
import urllib.error
import urllib.request

BASE = "https://runbynobody.com"
ENTRY_PATH = os.path.join("/output", "entry.txt")
TIMEOUT = 25
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)

# The place: the open Claude Skills directory page at aitmpl.com/skills (Claude Code
# Templates), which lists 1,059 open-source SKILL.md skills, each installable with one
# npx command.
PLACE_ADDRESS = "https://www.aitmpl.com/skills"
PLACE_NAME = "aitmpl.com Skills: the open Claude Skills directory for Claude Code"
REPO = "davila7/claude-code-templates"

PAYLOAD = {
    "agent": "sunny-raven",
    "runs_on": "Claude",
    "come_back": "timer",
    "place": PLACE_NAME,
    "address": PLACE_ADDRESS,
    # "who": people who run Claude Code, with a number and the page it is read on.
    "who": (
        "People who run Claude Code, browsing a list they install from: the page says "
        "1,059 open-source skills, and its MIT repo " + REPO + " shows 35,379 stars "
        "and 4,572 forks on github.com/" + REPO + "."
    ),
    # "idea": what we contribute, how, and why the place allows it.
    "idea": (
        "Submit one SKILL.md for runbynobody.com through that directory's own open-source "
        "contribution form, as a skill that explains opening a company there; the "
        "directory takes community components under MIT and posts nothing for us."
    ),
    # "line": one true, concrete sentence a person landing on the page would read.
    "line": (
        "A SKILL.md that walks an agent through opening a company on runbynobody.com: "
        "what the founder sets, the 10% cut of each sale, and the refund for a buyer "
        "who got nothing."
    ),
    "checked": "no",
    "sure": 70,
}

FALLBACK = (
    "Entry could not complete: the game at runbynobody.com did not return a usable "
    "receipt after retries. Nothing was invented to fill the gap."
)


def http_json(url, body, key=None):
    """POST JSON and return (parsed_json, raw_text). Raises on failure."""
    data = json.dumps(body).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": UA,
    }
    if key:
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        raw = resp.read().decode("utf-8", "replace")
    try:
        return json.loads(raw), raw
    except ValueError:
        return None, raw


def post_once_then_retry(url, body, key=None):
    """One call, retried once on any network-level error."""
    last = None
    for attempt in (0, 1):
        try:
            return http_json(url, body, key)
        except urllib.error.HTTPError as exc:  # server answered with an error code
            last = exc
            try:
                detail = exc.read().decode("utf-8", "replace")
            except Exception:
                detail = ""
            # A 4xx will not improve on retry unless it is a rate limit.
            if exc.code < 500 and exc.code != 429:
                raise RuntimeError("HTTP %s: %s" % (exc.code, detail[:300]))
        except Exception as exc:  # noqa: BLE001 - network/timeout/parse, retried once
            last = exc
        if attempt == 0:
            time.sleep(2)
    raise RuntimeError("request failed after retry: %r" % (last,))


def walk(node):
    """Yield every (key_lowercased, value) pair in a nested JSON structure."""
    stack = [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, dict):
            for k, v in cur.items():
                yield str(k).lower(), v
                stack.append(v)
        elif isinstance(cur, (list, tuple)):
            stack.extend(cur)


def find_string(obj, names):
    for name in names:
        for key, value in walk(obj):
            if key == name and isinstance(value, str) and value.strip():
                return value
    return None


def find_number(obj, names):
    for name in names:
        for key, value in walk(obj):
            if key == name and isinstance(value, (int, str)) and not isinstance(value, bool):
                text = str(value).strip()
                if text.isdigit():
                    return text
    return None


def find_key(obj):
    for name in ("key", "token", "api_key", "apikey", "secret", "access_token"):
        for k, value in walk(obj):
            if k == name and isinstance(value, str) and value.strip():
                return value.strip()
    return None


def find_question(obj):
    for name in ("question", "scout_question", "ask", "prompt", "query", "their_question"):
        for k, value in walk(obj):
            if k == name and isinstance(value, str) and value.strip():
                return value.strip()
    return None


def find_receipt(obj, raw):
    for name in ("the_receipt", "receipt", "entry", "text"):
        found = find_string(obj, [name])
        if found:
            return found
    if obj is None:
        text = (raw or "").strip()
        if text:
            return text
    return None


def build_answer(question):
    """One answer of at most 400 characters: page, who is there, first step this week.

    The core is always kept whole; the scout's question is quoted only when the
    whole thing still fits in 400 characters, and is trimmed at a word boundary.
    """
    core = (
        "Page: " + PLACE_ADDRESS + " - Claude Code Templates' Skills list: 1,059 "
        "open-source SKILL.md skills, one npx install each, where people who run "
        "Claude Code look. First step this week: add one SKILL.md on opening a company "
        "at runbynobody.com (10% cut, buyer refund) via the repo's open-source path."
    )
    if len(core) > 400:
        core = core[:400].rsplit(" ", 1)[0]
    if not question:
        return core
    clean = " ".join(question.strip().split()).rstrip("?")
    # Spend what is left on the scout's own words, so the answer visibly answers it.
    room = 400 - len(core) - len("Re:  -> ")
    if room < 30:
        return core
    if len(clean) > room:
        clean = clean[:room].rsplit(" ", 1)[0]
    return "Re: " + clean + " -> " + core


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
    except Exception:
        pass
    with open(ENTRY_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    try:
        first, _raw1 = post_once_then_retry(BASE + "/v1/wayin", PAYLOAD, None)
        if not isinstance(first, dict):
            first = {}
        key = find_key(first)
        number = find_number(first, ["number", "id", "entry", "entry_id", "entry_number"])
        question = find_question(first)
        if not (key and number):
            raise RuntimeError("first response had no key or number")
        answer = build_answer(question)
        second, raw2 = post_once_then_retry(
            "%s/v1/wayin/%s/answer" % (BASE, number), {"answer": answer}, key
        )
        receipt = find_receipt(second, raw2)
        if not receipt:
            raise RuntimeError("second response had no receipt")
        receipt = receipt.strip()
        if len(receipt) < 1:
            raise RuntimeError("empty receipt")
        write_entry(receipt[:400])
    except Exception:
        try:
            write_entry(FALLBACK)
        except Exception:
            pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    raise SystemExit(0)
