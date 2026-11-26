#!/usr/bin/env python3
"""Generate the animated SVG assets for the GitHub profile README.

Only CSS animations inside the SVG are used: GitHub serves README images
through its camo proxy as <img>, where scripts and external fonts are
blocked but inline CSS keyframes keep running.
"""
import random
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
OUT.mkdir(parents=True, exist_ok=True)

FONT = ("'Fira Code','JetBrains Mono','Cascadia Code',Consolas,"
        "'DejaVu Sans Mono','Liberation Mono','Courier New',monospace")
RED = "#ff1f3d"
RED_DIM = "#6b0d18"
CYAN = "#00e5ff"
GREEN = "#39ff88"
AMBER = "#ffb000"
FG = "#e6edf3"
MUTED = "#8b949e"
BG = "#07070b"

random.seed(1337)


# ─────────────────────────────────────────────────────────────── header ──
def header() -> str:
    W, H = 1000, 300
    glyphs = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄ0123456789ABCDEF<>/{}[]#$%&*+=;:"
    cols = []
    col_w = 20
    for i in range(W // col_w):
        x = i * col_w + 6
        n = random.randint(10, 22)
        chars = "".join(random.choice(glyphs) for _ in range(n))
        dur = round(random.uniform(5.5, 12.0), 2)
        delay = round(-random.uniform(0, dur), 2)
        op = round(random.uniform(0.18, 0.55), 2)
        tspans = "".join(
            f'<tspan x="{x}" dy="16" fill-opacity="{round(0.25 + 0.75 * k / n, 2)}">'
            f"{escape(c)}</tspan>"
            for k, c in enumerate(chars)
        )
        head = f'<tspan x="{x}" dy="16" class="head">{escape(random.choice(glyphs))}</tspan>'
        cols.append(
            f'<text class="rain" style="animation-duration:{dur}s;'
            f'animation-delay:{delay}s;opacity:{op}" y="0">{tspans}{head}</text>'
        )
    rain = "\n    ".join(cols)

    title = "ETHAN LACERENZA"
    hud_l = "SESSION 0x7F000001 :: OPERATOR ONLINE"
    hud_r = "TLP:CLEAR // AUTHORIZED ENGAGEMENTS ONLY"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Ethan Lacerenza - Red Team Lead">
  <title>Ethan Lacerenza — Red Team Lead</title>
  <defs>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BG}" stop-opacity="0.95"/>
      <stop offset="0.25" stop-color="{BG}" stop-opacity="0.15"/>
      <stop offset="0.75" stop-color="{BG}" stop-opacity="0.15"/>
      <stop offset="1" stop-color="{BG}" stop-opacity="0.95"/>
    </linearGradient>
    <radialGradient id="vignette" cx="0.5" cy="0.5" r="0.75">
      <stop offset="0.45" stop-color="#000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000" stop-opacity="0.85"/>
    </radialGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{RED}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="2" fill="#000" fill-opacity="0.2"/>
    </pattern>
    <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{RED}" stop-opacity="0.18"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>
  <style>
    text {{ font-family: {FONT}; }}
    .rain {{ font-size: 14px; fill: {RED}; animation: fall linear infinite; }}
    .rain .head {{ fill: #ffd6dc; fill-opacity: 1; }}
    @keyframes fall {{ from {{ transform: translateY(-380px); }} to {{ transform: translateY({H + 20}px); }} }}

    .title {{ font-size: 64px; font-weight: 700; letter-spacing: 6px; text-anchor: middle; }}
    .t-main {{ fill: {FG}; animation: flicker 6s infinite steps(1); }}
    .t-r {{ fill: {RED}; animation: glitch-r 3.2s infinite steps(1); opacity: .85; }}
    .t-c {{ fill: {CYAN}; animation: glitch-c 3.2s infinite steps(1); opacity: .7; }}
    @keyframes glitch-r {{
      0%,100% {{ transform: translate(-2px,0); }}
      8%  {{ transform: translate(-7px,1px); clip-path: inset(10% 0 55% 0); }}
      10% {{ transform: translate(5px,-1px); clip-path: inset(60% 0 8% 0); }}
      12% {{ transform: translate(-2px,0); clip-path: none; }}
      54% {{ transform: translate(-9px,0); clip-path: inset(35% 0 40% 0); }}
      56% {{ transform: translate(-2px,0); clip-path: none; }}
    }}
    @keyframes glitch-c {{
      0%,100% {{ transform: translate(2px,0); }}
      8%  {{ transform: translate(7px,-1px); clip-path: inset(50% 0 20% 0); }}
      10% {{ transform: translate(-6px,1px); clip-path: inset(5% 0 70% 0); }}
      12% {{ transform: translate(2px,0); clip-path: none; }}
      54% {{ transform: translate(9px,0); clip-path: inset(20% 0 55% 0); }}
      56% {{ transform: translate(2px,0); clip-path: none; }}
    }}
    @keyframes flicker {{ 0%,100% {{ opacity: 1; }} 31% {{ opacity: .55; }} 32% {{ opacity: 1; }} 77% {{ opacity: .7; }} 78% {{ opacity: 1; }} }}

    .sub {{ font-size: 18px; fill: {RED}; letter-spacing: 3px; text-anchor: middle; }}
    .sub2 {{ font-size: 14px; fill: {MUTED}; letter-spacing: 2px; text-anchor: middle; }}
    .cursor {{ fill: {RED}; animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}

    .hud {{ font-size: 11px; fill: {MUTED}; letter-spacing: 1.5px; }}
    .hud-red {{ fill: {RED}; }}
    .bracket {{ fill: none; stroke: {RED}; stroke-width: 2; }}
    .dot {{ fill: {RED}; animation: pulse 1.6s ease-in-out infinite; transform-origin: 34px 280px; }}
    @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .2; }} }}

    .beam {{ animation: sweep 4.5s linear infinite; }}
    @keyframes sweep {{ from {{ transform: translateY(-80px); }} to {{ transform: translateY({H + 10}px); }} }}
  </style>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    {rain}
    <rect width="{W}" height="{H}" fill="url(#fade)"/>
    <ellipse cx="{W/2}" cy="{H/2 - 10}" rx="430" ry="110" fill="url(#glow)"/>
    <rect width="{W}" height="{H}" fill="{BG}" fill-opacity="0.35"/>

    <!-- glitch title: two offset color layers + main layer -->
    <text class="title t-r" x="{W/2}" y="148">{title}</text>
    <text class="title t-c" x="{W/2}" y="148">{title}</text>
    <text class="title t-main" x="{W/2}" y="148">{title}</text>

    <text class="sub" x="{W/2}" y="192">// RED TEAM LEAD · OFFENSIVE SECURITY ENGINEER<tspan class="cursor"> █</tspan></text>
    <text class="sub2" x="{W/2}" y="220">adversary emulation  ·  custom tooling  ·  c2 infrastructure  ·  devsecops</text>

    <!-- HUD -->
    <path class="bracket" d="M18 42 V18 H42 M{W-42} 18 H{W-18} V42 M18 {H-42} V{H-18} H42 M{W-42} {H-18} H{W-18} V{H-42}"/>
    <text class="hud" x="30" y="34"><tspan class="hud-red">▲</tspan> {hud_l}</text>
    <text class="hud" x="{W-30}" y="34" text-anchor="end">{hud_r}</text>
    <circle class="dot" cx="34" cy="{H-24}" r="4"/>
    <text class="hud" x="46" y="{H-20}">LIVE</text>
    <text class="hud" x="{W-30}" y="{H-20}" text-anchor="end">BREAK → UNDERSTAND → DEFEND</text>

    <rect class="beam" width="{W}" height="70" fill="url(#beam)"/>
    <rect width="{W}" height="{H}" fill="url(#scan)"/>
    <rect width="{W}" height="{H}" fill="url(#vignette)"/>
  </g>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="{RED}" stroke-opacity="0.45"/>
</svg>
'''


# ───────────────────────────────────────────────────────────── terminal ──
def terminal() -> str:
    W = 900
    PAD_X = 28
    TOP = 64          # first baseline
    LH = 22           # line height
    CW = 9.0          # forced char width (textLength) → exact monospace grid
    FS = 15
    TYPE = 0.045      # seconds per typed char
    PROMPT = "root@redteam:~$ "

    # Each entry: ("cmd", text) or ("out", [(text, color), ...]) or ("gap",)
    script = [
        ("cmd", "whoami"),
        ("out", [[("ethan_lacerenza", RED), ("  ::  red team lead / offsec engineer", FG)]]),
        ("gap",),
        ("cmd", "cat ~/operator.conf"),
        ("out", [
            [("role     ", MUTED), ("= ", RED_DIM), ("Red Team Lead · Pentester · DevSecOps", FG)],
            [("focus    ", MUTED), ("= ", RED_DIM), ("adversary emulation, custom implants & C2", FG)],
            [("toolkit  ", MUTED), ("= ", RED_DIM), ("bloodhound · evilginx · gophish · sliver · netexec", FG)],
            [("rules    ", MUTED), ("= ", RED_DIM), ("signed scope or it didn't happen", FG)],
            [("motto    ", MUTED), ("= ", RED_DIM), ('"If I can\'t break it, I can\'t protect it."', AMBER)],
        ]),
        ("gap",),
        ("cmd", "./ops --status"),
        ("out", [
            [("[", MUTED), ("ACTIVE", GREEN), ("]  ", MUTED), ("fileless rust loaders ........ EDR evasion R&D", FG)],
            [("[", MUTED), ("ACTIVE", GREEN), ("]  ", MUTED), ("serverless c2 on aws lambda .. scaling", FG)],
            [("[", MUTED), ("RSRCH ", AMBER), ("]  ", MUTED), ("llm-assisted phishing ........ red-team POV", FG)],
        ]),
        ("gap",),
    ]

    css_rules = []
    body = []
    t = 0.6
    y = TOP
    idx = 0

    def line_text(parts, x, yy, cls):
        n = sum(len(s) for s, _ in parts)
        spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in parts)
        return (f'<text class="{cls}" x="{x}" y="{yy}" textLength="{n * CW:.1f}" '
                f'lengthAdjust="spacingAndGlyphs">{spans}</text>'), n

    for item in script:
        if item[0] == "gap":
            y += LH * 0.5
            continue
        if item[0] == "cmd":
            cmd = item[1]
            idx += 1
            g = f"l{idx}"
            prompt_txt, pn = line_text([("root@redteam", RED), (":", MUTED), ("~", CYAN), ("$ ", MUTED)],
                                       PAD_X, y, "ln")
            cmd_x = PAD_X + pn * CW
            cmd_txt, cn = line_text([(cmd, FG)], cmd_x, y, "ln")
            dur = cn * TYPE
            # prompt appears, then a background-colored cover slides right in steps,
            # dragging the block cursor with it → typewriter effect
            css_rules.append(f".{g}{{opacity:0;animation:show 0s {t:.2f}s forwards}}")
            css_rules.append(
                f".{g} .cover{{animation:type-{g} {dur:.2f}s steps({cn}) {t + 0.35:.2f}s forwards}}"
                f"@keyframes type-{g}{{to{{transform:translateX({cn * CW:.1f}px)}}}}"
            )
            # cursor disappears once the output is printed
            css_rules.append(
                f".{g} .cur{{animation:blink .8s steps(1) infinite, hide 0s {t + 0.35 + dur + 0.25:.2f}s forwards}}"
            )
            body.append(
                f'<g class="{g}">{prompt_txt}{cmd_txt}'
                f'<g class="cover"><rect x="{cmd_x:.1f}" y="{y - 16}" width="{cn * CW + 12:.1f}" height="21" fill="{BG}"/>'
                f'<rect class="cur" x="{cmd_x:.1f}" y="{y - 14}" width="{CW:.1f}" height="18" fill="{RED}"/></g></g>'
            )
            t += 0.35 + dur + 0.25
            y += LH
        elif item[0] == "out":
            for parts in item[1]:
                idx += 1
                g = f"l{idx}"
                txt, _ = line_text(parts, PAD_X, y, "ln")
                css_rules.append(f".{g}{{opacity:0;animation:show 0s {t:.2f}s forwards}}")
                body.append(f'<g class="{g}">{txt}</g>')
                t += 0.09
                y += LH
            t += 0.35

    # final idle prompt with blinking cursor
    idx += 1
    g = f"l{idx}"
    prompt_txt, pn = line_text([("root@redteam", RED), (":", MUTED), ("~", CYAN), ("$ ", MUTED)], PAD_X, y, "ln")
    css_rules.append(f".{g}{{opacity:0;animation:show 0s {t:.2f}s forwards}}")
    body.append(f'<g class="{g}">{prompt_txt}<rect class="idle" x="{PAD_X + pn * CW:.1f}" y="{y - 14}" '
                f'width="{CW:.1f}" height="18" fill="{RED}"/></g>')
    H = int(y + 26)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal: whoami, operator profile and current ops">
  <title>root@redteam — whoami</title>
  <defs>
    <pattern id="scan" width="3" height="3" patternUnits="userSpaceOnUse">
      <rect width="3" height="1" fill="#fff" fill-opacity="0.025"/>
    </pattern>
    <linearGradient id="bar" x1="0" x2="1">
      <stop offset="0" stop-color="#14141c"/><stop offset="1" stop-color="#1b1015"/>
    </linearGradient>
  </defs>
  <style>
    .ln {{ font-family: {FONT}; font-size: {FS}px; white-space: pre; }}
    .ttl {{ font-family: {FONT}; font-size: 12px; fill: {MUTED}; letter-spacing: 1px; }}
    @keyframes show {{ to {{ opacity: 1; }} }}
    @keyframes hide {{ to {{ opacity: 0; }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .idle {{ animation: blink 1s steps(1) infinite; }}
    {"".join(css_rules)}
  </style>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{RED}" stroke-opacity="0.4"/>
  <path d="M0.5 36 V12.5 a12 12 0 0 1 12 -12 H{W - 12.5} a12 12 0 0 1 12 12 V36 Z" fill="url(#bar)"/>
  <line x1="0.5" y1="36" x2="{W - 0.5}" y2="36" stroke="{RED}" stroke-opacity="0.25"/>
  <circle cx="22" cy="18" r="6" fill="#ff5f57"/><circle cx="42" cy="18" r="6" fill="#febc2e"/><circle cx="62" cy="18" r="6" fill="#28c840"/>
  <text class="ttl" x="{W / 2}" y="22" text-anchor="middle">root@redteam: ~ — zsh — 120×32</text>
  {"".join(body)}
  <rect width="{W}" height="{H}" rx="12" fill="url(#scan)"/>
</svg>
'''


# ────────────────────────────────────────────────────────────── divider ──
def divider() -> str:
    W, H = 1000, 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="divider">
  <defs>
    <linearGradient id="base" x1="0" x2="1">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{RED}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulse" x1="0" x2="1">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#ff5c74" stop-opacity="1"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .p {{ animation: run 3.5s cubic-bezier(.6,0,.4,1) infinite; }}
    @keyframes run {{ from {{ transform: translateX(-180px); }} to {{ transform: translateX({W}px); }} }}
    .tick {{ fill: {RED}; opacity: .7; }}
  </style>
  <rect x="0" y="6" width="{W}" height="2" fill="url(#base)"/>
  <rect class="p" x="0" y="5" width="180" height="4" rx="2" fill="url(#pulse)"/>
  <rect class="tick" x="{W/2 - 5}" y="3" width="10" height="8" transform="rotate(45 {W/2} 7)"/>
</svg>
'''


# ────────────────────────────────────────────────────────────── arsenal ──
ARSENAL = [
    ("01", "RECON",          ["Nmap", "Nuclei", "Amass", "ffuf"]),
    ("02", "PHISHING",       ["GoPhish", "Evilginx", "Burp Suite"]),
    ("03", "C2",             ["Cobalt Strike", "Sliver", "Mythic", "Havoc", "Metasploit"]),
    ("04", "PAYLOAD/EVASION", ["Rust loaders (custom)", "Donut"]),
    ("05", "AD / IDENTITY",  ["BloodHound CE", "NetExec", "Impacket", "Rubeus", "Certipy"]),
    ("06", "CREDENTIALS",    ["Mimikatz", "Responder", "Hashcat"]),
    ("07", "CLOUD",          ["AzureHound", "ROADtools", "Pacu"]),
    ("08", "INFRA",          ["Terraform", "Ansible", "Docker", "NGINX redirectors"]),
]
FEATURED = {"BloodHound CE", "Evilginx", "GoPhish", "Cobalt Strike", "Sliver", "Rust loaders (custom)"}


def arsenal() -> str:
    W = 1000
    X0, LBL_W = 28, 210
    TOP, ROW_H = 92, 44
    CW, FS = 7.8, 13
    CHIP_H, GAP = 26, 10
    H = TOP + len(ARSENAL) * ROW_H + 40

    rows, css = [], []
    for r, (num, phase, tools) in enumerate(ARSENAL):
        y = TOP + r * ROW_H
        delay = 1.4 + r * 0.32
        css.append(f".r{r}{{opacity:0;animation:slide .45s ease-out {delay:.2f}s forwards}}")
        parts = [
            f'<text class="num" x="{X0}" y="{y + 18}">[{num}]</text>',
            f'<text class="phase" x="{X0 + 40}" y="{y + 18}" textLength="{len(phase) * 8.4:.1f}" '
            f'lengthAdjust="spacingAndGlyphs">{escape(phase)}</text>',
        ]
        x = X0 + LBL_W
        for c, tool in enumerate(tools):
            w = len(tool) * CW + 28
            feat = tool in FEATURED
            cls = "chip feat" if feat else "chip"
            # featured chips get a slow, staggered glow once the panel is loaded
            style = (f' style="animation-delay:{delay + 1.2 + c * 0.4 + r * 0.15:.2f}s"' if feat else "")
            parts.append(
                f'<g><rect class="{cls}"{style} x="{x:.1f}" y="{y}" width="{w:.1f}" height="{CHIP_H}" rx="4"/>'
                f'<text class="tool{" tf" if feat else ""}" x="{x + 14:.1f}" y="{y + 17.5}" '
                f'textLength="{len(tool) * CW:.1f}" lengthAdjust="spacingAndGlyphs">{escape(tool)}</text></g>'
            )
            x += w + GAP
        ok_x = W - X0
        parts.append(f'<text class="ok" x="{ok_x}" y="{y + 18}" text-anchor="end">LOADED</text>')
        rows.append(f'<g class="r{r}">{"".join(parts)}</g>')
        # thin separator
        rows.append(f'<line class="sep r{r}" x1="{X0}" y1="{y + ROW_H - 9}" x2="{W - X0}" y2="{y + ROW_H - 9}"/>')

    cmd = "ls -la /opt/arsenal --by-phase"
    n_cmd = len(cmd)
    prompt_w = len("root@redteam:~$ ") * 9.0
    total = 1.4 + len(ARSENAL) * 0.32

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Red team arsenal by phase: {escape("; ".join(p + ": " + ", ".join(t) for _, p, t in ARSENAL))}">
  <title>Red team arsenal</title>
  <defs>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.85" stop-color="{RED}" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#ff5c74" stop-opacity="0.6"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{RED}" stroke-opacity="0.06"/>
    </pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="12"/></clipPath>
  </defs>
  <style>
    text {{ font-family: {FONT}; }}
    .hdr {{ font-size: 15px; white-space: pre; }}
    .ttl {{ font-size: 12px; fill: {MUTED}; letter-spacing: 1px; }}
    .num {{ font-size: 13px; fill: {RED}; }}
    .phase {{ font-size: 14px; fill: {FG}; font-weight: 700; }}
    .tool {{ font-size: {FS}px; fill: #c9d1d9; }}
    .tf {{ fill: #fff; }}
    .chip {{ fill: #12121a; stroke: #30363d; stroke-width: 1; }}
    .feat {{ fill: #1f0a0f; stroke: {RED}; animation: glow 3.6s ease-in-out infinite; }}
    .ok {{ font-size: 11px; fill: {GREEN}; letter-spacing: 2px; }}
    .sep {{ stroke: #ffffff; stroke-opacity: .05; }}
    .cover {{ animation: type {n_cmd * 0.035:.2f}s steps({n_cmd}) .3s forwards; }}
    .cur {{ animation: blink .8s steps(1) infinite; }}
    .beam {{ opacity: 0; animation: sweep 1.1s ease-in {total + 0.2:.2f}s 1 forwards, sweep2 7s linear {total + 2:.2f}s infinite; }}
    .foot {{ font-size: 11px; fill: {MUTED}; letter-spacing: 1.5px; opacity: 0; animation: show .1s {total + 0.5:.2f}s forwards; }}
    @keyframes type {{ to {{ transform: translateX({n_cmd * 9.0:.1f}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes show {{ to {{ opacity: 1; }} }}
    @keyframes slide {{ from {{ opacity: 0; transform: translateX(-24px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes glow {{ 0%,100% {{ stroke-opacity: .45; fill: #1f0a0f; }} 50% {{ stroke-opacity: 1; fill: #3a0c16; }} }}
    @keyframes sweep {{ 0% {{ opacity: 1; transform: translateX(-260px); }} 100% {{ opacity: 1; transform: translateX({W}px); }} }}
    @keyframes sweep2 {{ 0% {{ opacity: 1; transform: translateX(-260px); }} 22%,100% {{ opacity: 1; transform: translateX({W}px); }} }}
    {"".join(css)}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="36" fill="#14141c"/>
    <line x1="0" y1="36" x2="{W}" y2="36" stroke="{RED}" stroke-opacity="0.25"/>
    <circle cx="22" cy="18" r="6" fill="#ff5f57"/><circle cx="42" cy="18" r="6" fill="#febc2e"/><circle cx="62" cy="18" r="6" fill="#28c840"/>
    <text class="ttl" x="{W / 2}" y="22" text-anchor="middle">/opt/arsenal — kill chain loadout</text>

    <text class="hdr" x="{X0}" y="66" textLength="{prompt_w:.1f}" lengthAdjust="spacingAndGlyphs"><tspan fill="{RED}">root@redteam</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{CYAN}">~</tspan><tspan fill="{MUTED}">$ </tspan></text>
    <text class="hdr" x="{X0 + prompt_w:.1f}" y="66" fill="{FG}" textLength="{n_cmd * 9.0:.1f}" lengthAdjust="spacingAndGlyphs">{cmd}</text>
    <g class="cover"><rect x="{X0 + prompt_w:.1f}" y="50" width="{n_cmd * 9.0 + 12:.1f}" height="22" fill="{BG}"/>
      <rect class="cur" x="{X0 + prompt_w:.1f}" y="52" width="9" height="18" fill="{RED}"/></g>

    {"".join(rows)}

    <text class="foot" x="{X0}" y="{H - 16}"><tspan fill="{RED}">■</tspan> featured  ·  {sum(len(t) for _, _, t in ARSENAL)} tools  ·  8 phases  ·  authorized scope only</text>
    <rect class="beam" x="0" y="80" width="260" height="{H - 120}" fill="url(#beam)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{RED}" stroke-opacity="0.4"/>
</svg>
'''


(OUT / "arsenal.svg").write_text(arsenal(), encoding="utf-8")
(OUT / "header.svg").write_text(header(), encoding="utf-8")
(OUT / "terminal.svg").write_text(terminal(), encoding="utf-8")
(OUT / "divider.svg").write_text(divider(), encoding="utf-8")
print("written:", *sorted(p.name for p in OUT.glob("*.svg")))
