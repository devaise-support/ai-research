"""
claude_api.py - Claude API 呼び出しの共通部品

要約・トレンドコメント・コンテンツ生成で使う Claude 呼び出しを1か所にまとめる。
モデルを替えるときはここの CLAUDE_MODEL だけを直す。

2026-12 移行メモ（claude-sonnet-4-5 は 2026-11-30 に廃止）:
  - モデルは claude-sonnet-5-5
  - Sonnet 5.5 は何も指定しないと考えてから答える（思考が既定でオン）。
    思考は max_tokens を消費するので、短い要約が途中で切れないよう
    thinking={"type": "between_tools"}（考えずに答える）を付けて、旧モデルと同じ動きにする。
  - 返答の先頭が text とは限らないため、content[0] ではなく text ブロックだけを集めて返す。
  - 安全面の判定で断られた場合はサーバー側で Claude Sonnet 5 に自動で切り替える（fallbacks="default"）。
    それでも断られたら例外にして、呼び出し元の Gemini フォールバックへ回す。
"""

CLAUDE_MODEL = "claude-sonnet-5-5"

_FALLBACK_BETA = "server-side-fallback-2026-07-01"


def create_text(client, *, system: str, user: str, max_tokens: int) -> str:
    """Claude に1回問い合わせ、返答の本文（text ブロックの連結）を返す。

    断られた・本文が空のときは RuntimeError を投げる。
    """
    response = client.beta.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
        thinking={"type": "between_tools"},
        betas=[_FALLBACK_BETA],
        # fallbacks は SDK の版によって引数に無いことがあるため extra_body で渡す
        extra_body={"fallbacks": "default"},
    )

    if response.stop_reason == "refusal":
        category = getattr(getattr(response, "stop_details", None), "category", None)
        raise RuntimeError(f"Claude が回答を断りました（category={category}）")

    text = "".join(block.text for block in response.content if block.type == "text").strip()
    if not text:
        raise RuntimeError(f"Claude の返答に本文がありません（stop_reason={response.stop_reason}）")
    return text
