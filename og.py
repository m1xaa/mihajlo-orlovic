"""Slike za deljenje linkova (1200x630). Treba google-chrome. Pokreni: python3 og.py"""
import subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from build import S, ROOT, e, svg
(ROOT / "og").mkdir(exist_ok=True)

def shot(s):
    slug, role, (fh, fb), (_, _, f, ft, _) = s["out"], s["label"], s["fonts"], s["c"]
    fam = fh.replace(" ", "+")
    html = f'''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={fam}&display=block">
<style>body{{margin:0;width:1200px;height:630px;display:flex;overflow:hidden;background:{f};color:{ft};font-family:"{fh}",serif}}svg{{width:570px;height:630px;flex:none}}div{{padding:0 50px;align-self:center;flex:1;min-width:0}}h1{{font-size:78px;line-height:1.05;margin:0 0 24px;font-weight:400}}p{{font:32px/1.3 sans-serif;margin:0}}</style>
<div><h1>Mihajlo Orlović</h1><p>{e(role)}</p></div>{svg(s)}'''
    with tempfile.TemporaryDirectory() as d:
        (p := __import__("pathlib").Path(d) / "k.html").write_text(html, encoding="utf-8")
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/profil", "--window-size=1200,630", "--virtual-time-budget=6000", f"--screenshot={ROOT}/og/{slug}.png", p.as_uri()], check=True, capture_output=True, timeout=50)

jobs = [dict(s, out=s["slug"], label=s["role"]) for s in S] + [dict(S[0], out="pocetna", label="Jedan čovek, deset karijera")]
with ThreadPoolExecutor(4) as x: list(x.map(shot, jobs))
