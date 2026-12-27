"""Writes a contradiction report as Markdown (report.md) and HTML (report.html, printable to PDF).

Each finding is a dict with: a, b (the two requirements, each with doc / line / text / citation),
status ("confirmed", "likely" or "possible") and who (why it was flagged).
Used by report_pv.py (LLM pipeline) and report_formal.py (Prolog pipeline).
"""
import html

TAG = {"confirmed": "✓ Confirmed", "likely": "Likely", "possible": "Worth a look"}


def cite(req):
    return f"{req['doc']}, line {req['line']} ({req['id']})"


def write_html(path, title, summary, items, possible):
    e = html.escape
    cards = []
    for n, it in enumerate(items + possible, start=1):
        if n == len(items) + 1:
            cards.append("<h2 class='maybe'>Worth a look (not counted)</h2>")
        cards.append(f"""<section class="card">
  <h2>{n}. <span class="docs">{e(it['a']['doc'])} ↔ {e(it['b']['doc'])}</span>
      <span class="badge {it['status']}">{TAG[it['status']]}</span></h2>
  <blockquote>“{e(it['a']['text'])}”<cite>{e(it['a']['citation'])}</cite></blockquote>
  <blockquote>“{e(it['b']['text'])}”<cite>{e(it['b']['citation'])}</cite></blockquote>
  <p class="who">Why: {e(it['who'])}</p>
</section>""")
    body = "\n".join(cards) if cards else "<p>No contradictions found.</p>"
    path.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title>
<style>
body{{font:15px/1.5 -apple-system,system-ui,Segoe UI,sans-serif;max-width:860px;margin:32px auto;padding:0 16px;color:#1d1d1f;background:#fff}}
h1{{font-size:24px;margin-bottom:4px}} .meta{{color:#666;margin-top:0}}
.card{{border:1px solid #ddd;border-radius:10px;padding:14px 18px;margin:14px 0;break-inside:avoid}}
.card h2{{font-size:16px;margin:0 0 8px;display:flex;justify-content:space-between;gap:8px}}
blockquote{{margin:8px 0;padding:6px 12px;border-left:3px solid #c0392b;background:#fbf4f3}}
cite{{display:block;font-style:normal;font-size:13px;color:#555;margin-top:2px}}
.who{{font-size:13px;color:#555;margin:6px 0 0}}
.badge{{font-size:12px;padding:1px 8px;border-radius:10px;background:#e7f7ef;color:#16865b;white-space:nowrap}}
.badge.likely{{background:#fff6e6;color:#7a5200}} .badge.possible{{background:#eee;color:#555}}
h2.maybe{{font-size:17px;margin-top:28px;color:#555}}
</style></head><body>
<h1>{e(title)}</h1><p class="meta">{e(summary)}</p>
{body}
</body></html>
""")


def write_markdown(path, title, summary, items, possible):
    n_conf = sum(it["status"] == "confirmed" for it in items)
    lines = [f"# {title}", "", summary, "",
             f"**{len(items)} contradictions found** ({n_conf} confirmed, {len(items) - n_conf} likely); "
             f"{len(possible)} more worth a look", ""]
    for n, it in enumerate(items + possible, start=1):
        if n == len(items) + 1:
            lines += ["## Worth a look (not counted)", ""]
        a, b = it["a"], it["b"]
        lines += [f"### {n}. {TAG[it['status']].upper()}: {a['doc']} ↔ {b['doc']}",
                  f"- \"{a['text']}\"  \n  *{a['citation']}*",
                  f"- \"{b['text']}\"  \n  *{b['citation']}*",
                  f"- Why: {it['who']}", ""]
    path.write_text("\n".join(lines))
