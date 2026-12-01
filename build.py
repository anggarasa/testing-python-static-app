"""Static site generator NalarData Labs berbasis Python 3.13 stdlib."""
from __future__ import annotations

import html
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    data = json.loads(Path("content.json").read_text(encoding="utf-8"))
    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    pillars_html = "\n".join(
        f"""        <article class="card">
          <span class="eyebrow">{html.escape(p['code'])}</span>
          <h3>{html.escape(p['title'])}</h3>
          <p class="muted">{html.escape(p['desc'])}</p>
        </article>"""
        for p in data["pillars"]
    )

    page = f"""<!doctype html>
<html lang="id">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{html.escape(data['brand'])} — AI &amp; Business Intelligence Consulting</title>
    <style>
      * {{ box-sizing: border-box; }}
      body {{
        margin: 0;
        min-height: 100vh;
        font-family: system-ui, -apple-system, sans-serif;
        background: #080d1a;
        color: #f1f5f9;
        background-image:
          linear-gradient(to right, rgba(56, 189, 248, 0.06) 1px, transparent 1px),
          linear-gradient(to bottom, rgba(56, 189, 248, 0.06) 1px, transparent 1px);
        background-size: 46px 46px;
      }}
      .wrap {{ max-width: 1060px; margin: 0 auto; padding: 0 1.5rem 4.5rem; }}
      header {{ border-bottom: 1px solid rgba(56,189,248,0.18); background: rgba(8,13,26,0.9); backdrop-filter: blur(10px); }}
      .nav-bar {{ max-width: 1060px; margin: 0 auto; padding: 0 1.5rem; height: 64px; display: flex; align-items: center; justify-content: space-between; }}
      .eyebrow {{ font-family: monospace; font-size: 11px; letter-spacing: 0.1em; color: #38bdf8; text-transform: uppercase; }}
      .hero {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 2rem; align-items: center; padding-top: 3.5rem; }}
      h1 {{ font-size: clamp(2rem, 4.5vw, 3.2rem); line-height: 1.08; margin: 12px 0; }}
      .accent {{ color: #a78bfa; }}
      .muted {{ color: #94a3b8; line-height: 1.65; font-size: 14px; }}
      .panel {{ border: 1px solid rgba(56,189,248,0.25); border-radius: 16px; padding: 1.5rem; background: #0f172a; }}
      .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin-top: 2rem; }}
      .card {{ border: 1px solid rgba(255,255,255,0.1); border-radius: 14px; padding: 1.4rem; background: #0f172a; }}
      .card h3 {{ margin: 8px 0 6px; font-size: 17px; }}
      .calc {{ margin-top: 2rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; align-items: center; }}
      input[type=range] {{ width: 100%; accent-color: #38bdf8; }}
      @keyframes neural-flow {{ from {{ stroke-dashoffset: 220; }} to {{ stroke-dashoffset: 0; }} }}
      .neural-beam {{ stroke-dasharray: 40 180; animation: neural-flow 2.5s linear infinite; }}
    </style>
  </head>
  <body>
    <header>
      <div class="nav-bar">
        <strong>{html.escape(data['brand'])}</strong>
        <span class="eyebrow">Python {sys.version.split()[0]} + Dockerfile Static</span>
      </div>
    </header>

    <main class="wrap">
      <section class="hero">
        <div>
          <span class="eyebrow stagger">Data Engineering &amp; Applied AI</span>
          <h1 class="stagger">{html.escape(data['tagline'].split('&')[0])} &amp; <span class="accent">{html.escape(data['tagline'].split('&')[1])}</span></h1>
          <p class="muted stagger">{html.escape(data['subtitle'])}</p>
          <p class="eyebrow stagger" style="margin-top: 14px; color: #7dd3fc;">Built cleanly at {built_at}</p>
        </div>

        <div class="panel stagger">
          <div style="display:flex; justify-content:space-between; font-family:monospace; font-size:11px; color:#94a3b8;">
            <span>FEATURE PIPELINE TOPOLOGY</span>
            <span style="color:#34d399;">98.2% F1</span>
          </div>
          <svg viewBox="0 0 380 165" style="width:100%; margin-top:10px;" aria-label="Diagram pipeline data NalarData">
            <path class="draw-line" d="M 30 45 L 180 85 L 350 40" fill="none" stroke="rgba(56,189,248,0.45)" stroke-width="2" />
            <path class="draw-line" d="M 30 125 L 180 85 L 350 125" fill="none" stroke="rgba(167,139,250,0.45)" stroke-width="2" />
            <path class="neural-beam" d="M 30 45 L 180 85 L 350 40" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linecap="round" />
            <circle cx="30" cy="45" r="6" fill="#38bdf8" />
            <circle cx="30" cy="125" r="6" fill="#a78bfa" />
            <circle cx="180" cy="85" r="8" fill="#34d399" />
            <circle cx="350" cy="40" r="6" fill="#38bdf8" />
            <circle cx="350" cy="125" r="6" fill="#a78bfa" />
          </svg>
        </div>
      </section>

      <section class="cards">
{pillars_html}
      </section>

      <section class="panel calc">
        <div>
          <span class="eyebrow">SIMULASI EFISIENSI ANALITIK</span>
          <h2 style="margin: 8px 0;">Jam Laporan Manual Terselamatkan</h2>
          <label class="muted">
            Jumlah Tim Operasional: <strong id="team-val" style="color:#38bdf8;">8 tim</strong>
            <input id="team-range" type="range" min="2" max="40" value="8" />
          </label>
        </div>
        <div style="background:#080d1a; border:1px solid rgba(255,255,255,0.1); border-radius:12px; padding:1.25rem;">
          <span class="eyebrow" style="color:#94a3b8;">PENGHEMATAN WAKTU PER BULAN</span>
          <p id="hours-saved" style="font-family:monospace; font-size:2rem; font-weight:700; color:#34d399; margin:8px 0;">192 jam / bln</p>
        </div>
      </section>
    </main>

    <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.7/dist/gsap.min.js"></script>
    <script type="module">
      if (window.gsap) {{
        window.gsap.fromTo('.stagger', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.7, stagger: 0.08, ease: 'power3.out' }});
        document.querySelectorAll('.draw-line').forEach((p) => {{
          const l = p.getTotalLength();
          window.gsap.fromTo(p, {{ strokeDasharray: l, strokeDashoffset: l }}, {{ strokeDashoffset: 0, duration: 1.5 }});
        }});
      }}
      let animateFn = null;
      import('https://cdn.jsdelivr.net/npm/motion@11.13.5/+esm').then((m) => {{ animateFn = m.animate; }}).catch(() => {{}});
      const range = document.getElementById('team-range');
      const teamVal = document.getElementById('team-val');
      const hoursSaved = document.getElementById('hours-saved');
      range?.addEventListener('input', () => {{
        const n = Number(range.value);
        teamVal.textContent = `${{n}} tim`;
        hoursSaved.textContent = `${{n * 24}} jam / bln`;
        if (animateFn) animateFn(hoursSaved, {{ scale: [0.95, 1] }}, {{ duration: 0.25 }});
      }});
    </script>
  </body>
</html>
"""

    (out_dir / "index.html").write_text(page, encoding="utf-8")
    (out_dir / "404.html").write_text(
        page.replace(f"{html.escape(data['brand'])} — AI &amp; Business Intelligence Consulting", "404 · NalarData Labs"),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
