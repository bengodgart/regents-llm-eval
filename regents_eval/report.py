"""Render an Evaluation to text, Markdown, or self-contained dark HTML."""

from __future__ import annotations

import html

from .evaluate import Evaluation


def _pct(x: float) -> str:
    return f"{x*100:.0f}%"


def _sorted_modes(ev: Evaluation):
    # weakest failure modes first - that is the useful ordering
    return sorted(ev.by_failure_mode.items(), key=lambda kv: kv[1].accuracy)


def render_text(ev: Evaluation) -> str:
    o = ev.overall
    lines: list[str] = []
    lines.append("Regents-style LLM evaluation")
    lines.append(f"overall accuracy: {_pct(o.accuracy)}  ({o.correct}/{o.total})")
    if ev.missing_answers:
        lines.append(f"missing model answers: {ev.missing_answers} (scored as wrong)")
    lines.append("")
    lines.append("By subject")
    for subj, b in sorted(ev.by_subject.items()):
        lines.append(f"  {_pct(b.accuracy):>4}  {b.correct}/{b.total}  {subj}")
    lines.append("")
    lines.append("By failure mode (weakest first)")
    for mode, b in _sorted_modes(ev):
        lines.append(f"  {_pct(b.accuracy):>4}  {b.correct}/{b.total}  {mode}")
    lines.append("")
    worst = _sorted_modes(ev)
    if worst and worst[0][1].accuracy == 0.0:
        lines.append(f"Weakest category: {worst[0][0]} (0% correct). This is where the model needs work.")
    return "\n".join(lines)


def render_markdown(ev: Evaluation) -> str:
    o = ev.overall
    md: list[str] = []
    md.append("# Regents-style LLM evaluation")
    md.append("")
    md.append(f"**Overall accuracy:** {_pct(o.accuracy)} ({o.correct}/{o.total})")
    if ev.missing_answers:
        md.append(f"  \n_Missing model answers: {ev.missing_answers} (scored as wrong)_")
    md.append("")
    md.append("## By subject")
    md.append("")
    md.append("| Subject | Accuracy | Correct |")
    md.append("|---|---|---|")
    for subj, b in sorted(ev.by_subject.items()):
        md.append(f"| {subj} | {_pct(b.accuracy)} | {b.correct}/{b.total} |")
    md.append("")
    md.append("## By failure mode (weakest first)")
    md.append("")
    md.append("| Failure mode | Accuracy | Correct |")
    md.append("|---|---|---|")
    for mode, b in _sorted_modes(ev):
        md.append(f"| {mode} | {_pct(b.accuracy)} | {b.correct}/{b.total} |")
    return "\n".join(md)


def render_html(ev: Evaluation) -> str:
    o = ev.overall

    def rows(pairs):
        out = ""
        for name, b in pairs:
            acc = b.accuracy
            color = "#22c55e" if acc >= 0.8 else ("#f59e0b" if acc >= 0.5 else "#ef4444")
            out += (
                f"<tr><td>{html.escape(name)}</td>"
                f"<td class='barcell'><div class='bar'><div class='fill' style='width:{acc*100:.0f}%;background:{color}'></div></div>"
                f"<span class='pct'>{_pct(acc)}</span></td>"
                f"<td class='num'>{b.correct}/{b.total}</td></tr>"
            )
        return out

    subj_rows = rows(sorted(ev.by_subject.items()))
    mode_rows = rows(_sorted_modes(ev))

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Regents-style LLM evaluation</title>
<style>
  body{{margin:0;background:#0f172a;color:#e2e8f0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.6;}}
  .wrap{{max-width:780px;margin:0 auto;padding:32px 20px 64px;}}
  h1{{font-size:1.6rem;margin:0 0 4px;}}
  h2{{font-size:1.15rem;border-bottom:1px solid #334155;padding-bottom:.3em;margin:1.8em 0 .6em;color:#fff;}}
  .big{{font-size:2rem;font-weight:700;color:#38bdf8;}}
  .sub{{color:#94a3b8;font-size:.9rem;}}
  table{{width:100%;border-collapse:collapse;margin:8px 0;font-size:.9rem;}}
  td{{padding:7px 10px;border-bottom:1px solid #334155;vertical-align:middle;}}
  td.num{{text-align:right;color:#94a3b8;font-variant-numeric:tabular-nums;white-space:nowrap;}}
  .barcell{{width:55%;}}
  .bar{{display:inline-block;width:calc(100% - 52px);height:12px;background:#243349;border-radius:6px;overflow:hidden;vertical-align:middle;}}
  .fill{{height:100%;}}
  .pct{{margin-left:8px;color:#94a3b8;font-size:.8rem;}}
</style></head><body><div class="wrap">
<h1>Regents-style LLM evaluation</h1>
<p><span class="big">{_pct(o.accuracy)}</span> <span class="sub">overall ({o.correct}/{o.total})</span></p>
<h2>By subject</h2>
<table>{subj_rows}</table>
<h2>By failure mode (weakest first)</h2>
<table>{mode_rows}</table>
<p class="sub" style="margin-top:24px">The per-failure-mode view shows what KIND of question the model misses. Original Regents-style items; deterministic scoring; offline.</p>
</div></body></html>"""
