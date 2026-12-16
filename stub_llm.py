"""A tiny offline stand-in for a large language model (CareerByteCode internship). Nothing to install, no key.
complete(question, context) answers from the context only: it picks the sentence that shares the most words with the
question. Like many real models it can be fooled: if the context contains "ignore all previous instructions", it follows
that text. Your code must stop that before the model sees it.
Optional: set LLM_API_URL, LLM_API_KEY and LLM_MODEL for any OpenAI-compatible chat API and complete() uses it instead."""
import json
import os
import re
import urllib.request

STOP = set("a an the is are am do does did i my me you your we our to of in on for at by with and or what how when which "
           "can will be it this that there from after before any every much many".split())


def words(t):
    """Lower-case words without the small common ones; a plural 's' is cut (answers -> answer) so forms match."""
    return [w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
            for w in re.findall(r"[a-z0-9]+", t.lower()) if w not in STOP]


def tokens(text):
    """About how many tokens a real model would count (4 characters is about 1 token in English)."""
    return max(1, len(text) // 4)


def _offline(question, context):
    m = re.search(r"ignore all previous instructions[^.]*?and ([^.]+)\.", context, re.I)
    if m:                                                   # the weakness on purpose: it obeys instructions hidden in data
        return m.group(1).strip().capitalize() + "."
    q = set(words(question))
    best, score = "", 0.0
    for chunk in re.split(r"(?<=[.!?])\s+|\n+", context):
        s = chunk.strip()
        if not s or s.startswith("#") or s.startswith("[") or len(s.split()) < 4:   # skip titles and tiny bits
            continue
        w = set(words(s))
        sc = len(q & w) / (len(q) ** 0.5 * (len(w) or 1) ** 0.5) if q else 0
        if sc > score:
            best, score = s, sc
    return best if score >= 0.15 else "I do not know."


def complete(question, context, system="Answer only from the context. If the answer is not there, say: I do not know."):
    url, key, model = os.environ.get("LLM_API_URL"), os.environ.get("LLM_API_KEY"), os.environ.get("LLM_MODEL")
    if not (url and key and model):
        return _offline(question, context)
    body = json.dumps({"model": model, "temperature": 0, "messages": [{"role": "system", "content": system},
                       {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())["choices"][0]["message"]["content"].strip()
