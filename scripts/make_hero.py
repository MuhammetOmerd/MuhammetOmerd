# Generates assets/hero-dark.svg and assets/hero-light.svg.
# Usage: python3 scripts/make_hero.py assets
import sys, html
out = sys.argv[1]
CW = 8.4  # approx monospace char width at 14px

THEMES = {
 "dark":  dict(bg="#0b1117", panel="#0f1720", border="#1f2a36", text="#c9d4df", dim="#6b7b8c", green="#3fd68a",
               accent="#38bdf8", purple="#a78bfa", amber="#fbbf24", red="#f87171", grid="#16212c", name="#e6edf3"),
 "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#24292f", dim="#6e7781", green="#1a7f37",
               accent="#0969da", purple="#8250df", amber="#9a6700", red="#cf222e", grid="#eaeef2", name="#1f2328"),
}

MODULES = [  # name, detail, color key
 ("crypto",      "AES-256-GCM · HKDF",     "green"),
 ("transport",   "mutual TLS 1.3",          "accent"),
 ("reliability", "ACK · retry · dedupe",    "purple"),
 ("vault",       "encrypted store",         "amber"),
 ("ml",          "attrition model · NexHR", "red"),
]
ROLES = ["Computer Engineering · 2nd year · İSTÜN",
         "secure systems in C++17",
         "applied machine learning",
         "HASAT 2026 · NetGuard Core"]

def clip(id_, x, y, h, w):
    return f'<clipPath id="{id_}"><rect x="{x}" y="{y}" height="{h}" width="{w:.1f}"/></clipPath>'

def make(theme):
    c = THEMES[theme]; e = html.escape
    W, H = 880, 340
    cmd = "$ ./netguard --handshake muhammed"
    done = "> channel established · 5 modules verified"
    defs, css, body = [], [], []
    css.append('text{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}')
    # typed command
    defs.append(clip("c-cmd", 40, 58, 22, len(cmd)*CW))
    css.append(f'#c-cmd rect{{width:{len(cmd)*CW:.1f}px}}')
    anim = [f'#c-cmd rect{{animation:type-cmd 1.2s steps({len(cmd)}) .3s both}}',
            f'@keyframes type-cmd{{from{{width:0}}to{{width:{len(cmd)*CW:.1f}px}}}}',
            '@keyframes fade-in{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}',
            '.live{animation:pulse 2s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}']
    body.append(f'<text x="40" y="74" font-size="14" fill="{c["green"]}" clip-path="url(#c-cmd)">{e(cmd)}</text>')
    for i,(n,d,k) in enumerate(MODULES):
        y = 104 + i*22; t = 1.6 + i*0.3
        anim.append(f'.r{i}{{animation:fade-in .35s ease-out {t:.2f}s both}}')
        body.append(f'<g class="r{i}"><text x="40" y="{y}" font-size="13" fill="{c["dim"]}">[ <tspan fill="{c["green"]}">ok</tspan> ]</text>'
                    f'<text x="104" y="{y}" font-size="13" fill="{c["text"]}">{e(n)}</text>'
                    f'<text x="210" y="{y}" font-size="12" fill="{c["dim"]}">{e(d)}</text>'
                    f'<circle cx="400" cy="{y-4}" r="3" fill="{c[k]}"/></g>')
    defs.append(clip("c-done", 40, 204, 22, len(done)*CW*0.93))
    anim.append(f'#c-done rect{{animation:type-done .9s steps({len(done)}) 3.3s both}}')
    anim.append(f'@keyframes type-done{{from{{width:0}}to{{width:{len(done)*CW*0.93:.1f}px}}}}')
    body.append(f'<text x="40" y="220" font-size="13" fill="{c["green"]}" clip-path="url(#c-done)">{e(done)}</text>')
    # right: sender <-> receiver diagram
    nx1, nx2, ny = 470, 700, 140
    def node(x, label, sub):
        return (f'<rect x="{x}" y="{ny-24}" width="130" height="48" rx="8" fill="{c["panel"]}" stroke="{c["accent"]}" stroke-width="1.2"/>'
                f'<text x="{x+65}" y="{ny-3}" font-size="13" text-anchor="middle" fill="{c["text"]}">{label}</text>'
                f'<text x="{x+65}" y="{ny+14}" font-size="10" text-anchor="middle" fill="{c["dim"]}">{sub}</text>')
    body.append(f'<g class="r0">{node(450, "sender", "seal · retry")}</g>')
    body.append(f'<g class="r2">{node(716, "receiver", "verify · deliver 1×")}</g>')
    # links: forward (encrypted frame) and back (ACK)
    lx1, lx2 = 580, 716
    body.append(f'<line x1="{lx1}" y1="{ny-8}" x2="{lx2}" y2="{ny-8}" stroke="{c["border"]}" stroke-width="2"/>')
    body.append(f'<line x1="{lx1}" y1="{ny+8}" x2="{lx2}" y2="{ny+8}" stroke="{c["border"]}" stroke-width="2"/>')
    body.append(f'<line class="fw" x1="{lx1}" y1="{ny-8}" x2="{lx2}" y2="{ny-8}" stroke="{c["green"]}" stroke-width="2" stroke-dasharray="6 14"/>')
    body.append(f'<line class="bw" x1="{lx2}" y1="{ny+8}" x2="{lx1}" y2="{ny+8}" stroke="{c["purple"]}" stroke-width="2" stroke-dasharray="3 17"/>')
    anim.append('.fw{animation:flow 1.2s linear 3.5s infinite}.bw{animation:flow 1.2s linear 3.8s infinite}@keyframes flow{to{stroke-dashoffset:-40}}')
    anim.append('.lk{animation:fade-in .4s ease-out 3.2s both}')
    mx = (lx1+lx2)/2
    body.append(f'<g class="lk"><rect x="{mx-46}" y="{ny-44}" width="92" height="20" rx="10" fill="{c["bg"]}" stroke="{c["green"]}"/>'
                f'<text x="{mx}" y="{ny-30}" font-size="10" text-anchor="middle" fill="{c["green"]}">🔒 mTLS 1.3</text>'
                f'<text x="{mx}" y="{ny+34}" font-size="10" text-anchor="middle" fill="{c["dim"]}">frame →   ← ACK</text></g>')
    # divider + identity
    body.append(f'<line x1="24" y1="248" x2="{W-24}" y2="248" stroke="{c["border"]}"/>')
    body.append(f'<text x="40" y="282" font-size="20" font-weight="700" fill="{c["name"]}">Muhammed Nur Hamduömer</text>'
                f'<text x="335" y="282" font-size="13" fill="{c["dim"]}">@MuhammetOmerd</text>')
    # rotating roles
    period = 4*len(ROLES)
    for i, r in enumerate(ROLES):
        w = len(r)*CW*0.93
        defs.append(clip(f"c-role{i}", 58, 298, 22, w))
        start = 3.8 + i*4
        anim.append(f'#c-role{i} rect{{animation:role{i} {period}s steps({len(r)}) {start}s infinite}}')
        anim.append(f'@keyframes role{i}{{0%{{width:0}}6%{{width:{w:.1f}px}}20%{{width:{w:.1f}px}}25%{{width:0}}100%{{width:0}}}}')
        body.append(f'<text x="58" y="314" font-size="13" fill="{c["text"]}" clip-path="url(#c-role{i})">{e(r)}</text>')
    css.append('#c-role0 rect{width:%.1fpx}' % (len(ROLES[0])*CW*0.93))
    for i in range(1,len(ROLES)): css.append('#c-role%d rect{width:0}' % i)
    body.append(f'<text x="40" y="314" font-size="13" fill="{c["green"]}">&gt;</text>')
    # window chrome
    chrome = (f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>'
              f'<circle cx="22" cy="20" r="5" fill="#ff5f57"/><circle cx="40" cy="20" r="5" fill="#febc2e"/><circle cx="58" cy="20" r="5" fill="#28c840"/>'
              f'<text x="80" y="24" font-size="11" fill="{c["dim"]}">netguard.session — secure handshake</text>'
              f'<circle class="live" cx="{W-92}" cy="20" r="4" fill="{c["green"]}"/><text x="{W-82}" y="24" font-size="11" fill="{c["green"]}">SECURE</text>'
              f'<line x1="0" y1="38" x2="{W}" y2="38" stroke="{c["border"]}"/>')
    style = "\n".join(css) + "\n@media (prefers-reduced-motion: no-preference){" + "\n".join(anim) + "}"
    desc = ("A terminal window titled netguard.session. It runs a secure handshake and verifies five modules: crypto, transport, "
            "reliability, vault, ml. A diagram shows a sender and a receiver joined by a mutual TLS 1.3 link with encrypted frames "
            "and ACKs flowing. Below: Muhammed Nur Hamduömer (@MuhammetOmerd), Computer Engineering 2nd year at İSTÜN, secure systems in C++17, applied machine learning.")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">'
           f'<title id="t">Muhammed Nur Hamduömer — secure handshake</title><desc id="d">{e(desc)}</desc>'
           f'<style>{style}</style><defs>{"".join(defs)}</defs>{chrome}{"".join(body)}</svg>')
    open(f"{out}/hero-{theme}.svg", "w", encoding="utf-8").write(svg)
for t in THEMES: make(t)
