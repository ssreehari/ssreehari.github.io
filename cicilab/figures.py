# Illustrations for the eight project cards on research.html.
# Each figure is an inline SVG drawn in a 420 x 240 box. Colors come from the page theme
# (classes styled in assets/style.css), so the figures follow light and dark mode.
import math
import random
import re
from html import escape as e

W, H = 420, 240


def svg(key, title, body):
    return (f'<svg class="fig" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig-{key}-t">'
            f'<title id="fig-{key}-t">{e(title)}</title>'
            + body + '</svg>')


def box(x, y, w, h, lines=(), cls="bx", size=12.5, weight=600, sub=None, r=7):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
    lines = [lines] if isinstance(lines, str) else list(lines)
    n = len(lines) + (1 if sub else 0)
    lh = size + 3
    y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.36
    for i, t in enumerate(lines):
        out += f'<text x="{x + w / 2}" y="{y0 + i * lh:.1f}" text-anchor="middle" style="font-size:{size}px;font-weight:{weight}">{e(t)}</text>'
    if sub:
        out += f'<text class="t2" x="{x + w / 2}" y="{y0 + len(lines) * lh:.1f}" text-anchor="middle" style="font-size:{size - 2}px">{e(sub)}</text>'
    return out


def arrow(key, d, accent=False, dashed=False, width=None):
    """A line or curve with an arrowhead of fixed size. The tip is exactly at the end of the path.

    We draw the head ourselves, because browsers scale SVG markers with the width of the line."""
    long, half = (8.5, 4.2) if accent else (7, 3.4)
    n = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", d)]
    (px, py), (x, y) = n[-4:-2], n[-2:]                       # the point before the end gives the direction
    size = math.hypot(x - px, y - py)
    ux, uy = (x - px) / size, (y - py) / size
    bx, by = x - long * ux, y - long * uy                     # the line stops at the base of the head
    if "C" in d:
        n[-4:] = [px - long * ux, py - long * uy, bx, by]
        line = f"M{n[0]:g},{n[1]:g} C" + " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(n[2::2], n[3::2]))
    else:
        line = f"M{n[0]:g},{n[1]:g} L{bx + .5 * ux:.1f},{by + .5 * uy:.1f}"
    st = (' stroke-dasharray="4 3"' if dashed else '') + (f' style="stroke-width:{width}"' if width else '')
    head = f"M{x:.1f},{y:.1f} L{bx - half * uy:.1f},{by + half * ux:.1f} L{bx + half * uy:.1f},{by - half * ux:.1f} z"
    return f'<path class="{"arA" if accent else "ar"}" d="{line}"{st}/><path class="{"mka" if accent else "mk"}" d="{head}"/>'


def text(x, y, t, cls="", size=12, anchor="start", weight=None, italic=False):
    st = f"font-size:{size}px" + (f";font-weight:{weight}" if weight else "") + (";font-style:italic" if italic else "")
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}" text-anchor="{anchor}" style="{st}">{e(t)}</text>'


# 1. ENTIRE ---------------------------------------------------------------
def fig_entire():
    k = "entire"
    b = box(3, 96, 60, 48, ["Question"], size=12)
    b += arrow(k, "M63,120 L81,120")
    # small language model turning the question into a graph
    b += f'<rect class="bx" x="82" y="72" width="84" height="96" rx="7"/>'
    b += text(124, 92, "Small LM", anchor="middle", size=12.5, weight=600)
    nodes = [(101, 120), (124, 108), (147, 122), (114, 146), (139, 148)]
    for a, c in [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 3)]:
        b += f'<line class="edge" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[c][0]}" y2="{nodes[c][1]}"/>'
    for x, y in nodes:
        b += f'<circle class="node" cx="{x}" cy="{y}" r="4.5"/>'
    b += text(124, 162, "as a graph", cls="t2", size=10.5, anchor="middle")
    b += arrow(k, "M166,120 L183,120")
    # router
    b += '<path class="bx" d="M210,94 L236,120 L210,146 L184,120 z"/>'
    b += text(210, 124, "Router", anchor="middle", size=10.5, weight=600)
    # expert reasoners
    ys = [14, 46, 78, 110, 142]
    names = ["more fields", "Physics", "Mathematics", "Biology", "Economics"]
    for i, (y, n) in enumerate(zip(ys, names)):
        if i == 0:
            b += box(262, y, 78, 26, [n], cls="bxd", size=11, weight=500)
        else:
            b += box(262, y, 78, 26, [n], cls="bxa" if n == "Economics" else "bx", size=11)
        if n == "Economics":
            b += arrow(k, f"M236,120 C247,120 242,{y + 13} 260.5,{y + 13}", accent=True, width=2)
        else:
            b += f'<path class="thin" d="M236,120 C248,120 246,{y + 13} 262,{y + 13}"/>'
    b += text(301, 8, "expert reasoners", cls="t2", size=10.5, anchor="middle")
    # knowledge fetcher, used only when needed
    b += box(262, 198, 78, 36, ["Knowledge", "fetcher"], size=11)
    b += arrow(k, "M301,198 L301,170", dashed=True)
    b += text(291, 187, "facts, only when needed", cls="t2", size=10.5, anchor="end")
    # answer
    b += arrow(k, "M341,155 L356.5,155", accent=True, width=2)
    b += box(357, 128, 61, 54, ["Answer"], sub="or “not sure”", size=11)
    return svg(k, "ENTIRE: a small language model turns the question into a graph, a router sends it to one expert reasoner, "
                  "a knowledge fetcher supplies facts only when needed, and the model answers or says it is not sure.", b)


# 2. AI for Everyone ------------------------------------------------------
def fig_everyone():
    k = "everyone"
    b = box(120, 10, 180, 48, ["Shared model"], sub="merged from the local models", size=13)
    sites = [("Hospital", 10), ("Field station", 150), ("Company", 290)]
    for name, x in sites:
        b += f'<rect class="bx" x="{x}" y="128" width="120" height="104" rx="8"/>'
        b += text(x + 10, 146, name, size=11.5, weight=600)
        # data cylinder with a lock: the data stays at the site
        cx, cy = x + 28, 178
        b += (f'<path class="db" d="M{cx-16},{cy-12} v26 a16,5 0 0,0 32,0 v-26"/>'
              f'<ellipse class="db" cx="{cx}" cy="{cy-12}" rx="16" ry="5"/>')
        b += (f'<rect class="lock" x="{cx-6}" y="{cy+1}" width="12" height="9" rx="2"/>'
              f'<path class="lockh" d="M{cx-3.5},{cy+1} v-3 a3.5,3.5 0 0,1 7,0 v3"/>')
        b += text(cx, 222, "data stays", cls="t2", size=9.5, anchor="middle")
        # local model
        mx = x + 90
        pts = [(mx - 12, 170), (mx - 12, 190), (mx + 12, 162), (mx + 12, 180), (mx + 12, 198)]
        for a in (0, 1):
            for c in (2, 3, 4):
                b += f'<line class="edge" x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[c][0]}" y2="{pts[c][1]}"/>'
        for px, py in pts:
            b += f'<circle class="node" cx="{px}" cy="{py}" r="3.5"/>'
        b += text(mx, 222, "local model", cls="t2", size=9.5, anchor="middle")
        # only the model goes up
        tx = {10: 160, 150: 210, 290: 260}[x]
        b += arrow(k, f"M{mx},{156} C{mx},{100} {tx},{100} {tx},{59}", accent=True, width=2)
    b += text(414, 84, "models only", anchor="end", size=11.5, weight=600)
    b += text(414, 98, "with differential", cls="t2", size=10.5, anchor="end")
    b += text(414, 111, "privacy", cls="t2", size=10.5, anchor="end")
    return svg(k, "AI for Everyone: a hospital, a field station, and a company each keep their data and train a local model; "
                  "only the models, with differential privacy, are sent up and merged into one shared model.", b)


# 3. Ocean ----------------------------------------------------------------
def fig_ocean():
    k = "ocean"
    ins = ["Satellite imagery", "Whale tags", "Hydrophones", "Weather and season"]
    b = ""
    for i, t in enumerate(ins):
        y = 14 + i * 38
        b += box(6, y, 120, 30, [t], size=11)
        b += arrow(k, f"M126,{y + 15} C140,{y + 15} 140,104 150.5,104")
    b += '<circle class="bxa" cx="170" cy="104" r="19"/>'
    b += text(170, 108, "fuse", anchor="middle", size=11.5, weight=600)
    b += arrow(k, "M189,104 L207,104")
    # map
    b += '<rect class="sea" x="208" y="10" width="206" height="160" rx="8"/>'
    b += '<path class="land" d="M208,18 a8,8 0 0,1 8,-8 L270,10 C264,36 244,48 234,72 C226,92 216,98 208,102 z"/>'
    for rx, ry, op in [(52, 30, .14), (36, 20, .22), (20, 11, .34)]:
        b += f'<ellipse class="heat" cx="322" cy="72" rx="{rx}" ry="{ry}" opacity="{op}"/>'
    b += text(322, 34, "whale activity", anchor="middle", size=10.5, weight=600)
    b += '<path class="route-old" d="M232,156 L404,28"/>'
    b += '<path class="route" d="M232,156 C300,158 386,146 404,28"/>'
    b += '<circle class="node" cx="232" cy="156" r="3.5"/><circle class="node" cx="404" cy="28" r="3.5"/>'
    b += text(298, 128, "old route", size=10.5, cls="t2")
    b += text(300, 167, "new route", size=10.5, cls="t2")
    b += text(6, 190, "Inverse problem: find the smallest change in human activity", cls="t2", size=10.5)
    b += text(6, 204, "that gives a chosen improvement in ocean condition.", cls="t2", size=10.5)
    return svg(k, "Ocean health: satellite imagery, whale tags, hydrophones, and weather and season data are fused into a map of whale activity, "
                  "used to move a shipping route around the whales.", b)


# 4. Atomic agents ---------------------------------------------------------
def tile(x, y, w=30, h=24, accent=False, check=True):
    out = f'<rect class="{"bxa" if accent else "bx"}" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
    if check:
        out += f'<path class="check" d="M{x + w - 11},{y + 7} l3,3 l5,-6"/>'
    return out


def fig_atoms():
    k = "atoms"
    b = f'<rect class="bx" x="6" y="26" width="104" height="130" rx="8"/>'
    b += text(58, 44, "Logged traces", anchor="middle", size=11.5, weight=600)
    rnd = random.Random(4)
    for r in range(5):
        y = 58 + r * 19
        b += f'<line class="edge" x1="16" y1="{y + 4}" x2="100" y2="{y + 4}"/>'
        x = 18
        for _ in range(rnd.randint(4, 6)):
            b += f'<rect class="step" x="{x}" y="{y}" width="8" height="8" rx="2"/>'
            x += rnd.randint(11, 15)
    b += arrow(k, "M110,91 L127,91")
    b += f'<rect class="bx" x="128" y="26" width="118" height="130" rx="8"/>'
    b += text(187, 44, "Dictionary of atoms", anchor="middle", size=11, weight=600)
    for r in range(3):
        for c in range(3):
            b += tile(138 + c * 36, 56 + r * 32, accent=(r, c) in [(0, 1), (1, 2), (2, 0)])
    b += arrow(k, "M246,91 L265,91")
    b += text(338, 44, "New agent", anchor="middle", size=11.5, weight=600)
    xs = [266, 318, 370]
    for i, x in enumerate(xs):
        b += tile(x, 79, w=40, h=26, accent=True)
        if i < 2:
            b += arrow(k, f"M{x + 40},92 L{x + 51},92")
    b += text(338, 124, "composed from tested atoms", cls="t2", size=10.5, anchor="middle")
    # one atom, opened up
    b += f'<line class="edge" x1="6" y1="172" x2="414" y2="172" stroke-dasharray="3 3"/>'
    b += text(6, 190, "One atom", size=10.5, weight=600)
    b += box(6, 198, 54, 30, ["input"], size=11, weight=500)
    b += arrow(k, "M60,213 L78.5,213")
    b += box(80, 196, 160, 34, ["one call or one decision"], cls="bxa", size=11.5)
    b += arrow(k, "M240,213 L259,213")
    b += box(260, 198, 56, 30, ["output"], size=11, weight=500)
    b += '<path class="check" d="M326,209 l4,4 l8,-9" style="stroke-width:2.2"/>'
    b += text(342, 217, "post-condition", size=10.5, weight=600)
    return svg(k, "Atomic Agents: a dictionary of tested atoms is selected from logged agent traces, and new agents are composed from it. "
                  "Each atom takes an input, makes one call or one decision, returns an output, and has a post-condition.", b)


# 5. Cancer ---------------------------------------------------------------
def fig_cancer():
    k = "cancer"
    b = text(86, 20, "Treatment records", anchor="middle", size=11.5, weight=600)
    b += text(86, 33, "across many patients", cls="t2", size=10.5, anchor="middle")
    rnd = random.Random(11)
    shades = ["s1", "s2", "s3"]
    for r in range(6):
        y = 50 + r * 24
        b += f'<line class="edge" x1="10" y1="{y}" x2="162" y2="{y}"/>'
        b += f'<circle class="pt" cx="10" cy="{y}" r="3"/>'
        x = 26
        while x < 158:
            b += f'<circle class="{rnd.choice(shades)}" cx="{x}" cy="{y}" r="5.5"/>'
            x += rnd.randint(22, 34)
    b += arrow(k, "M166,110 L185,110")
    b += box(186, 84, 78, 52, ["Learned", "model"], size=12)
    b += arrow(k, "M264,110 L282,110")
    b += text(350, 74, "One patient", anchor="middle", size=11.5, weight=600)
    b += '<line class="edge" x1="288" y1="110" x2="408" y2="110"/>'
    b += '<circle class="pt" cx="288" cy="110" r="3"/>'
    for x, c in [(304, "s1"), (330, "s3"), (356, "s2")]:
        b += f'<circle class="{c}" cx="{x}" cy="110" r="6"/>'
    b += '<circle class="next" cx="388" cy="110" r="10"/>'
    b += text(388, 114.5, "?", anchor="middle", size=12, weight=700)
    b += text(388, 140, "proposed", anchor="middle", size=10.5, weight=600)
    b += text(388, 153, "next step", anchor="middle", size=10.5, weight=600)
    b += text(330, 182, "for the clinician to review", cls="t2", size=10.5, anchor="middle")
    b += text(10, 214, "Each circle is one treatment step.", cls="t2", size=10.5)
    b += text(10, 228, "We start with lung cancer.", cls="t2", size=10.5)
    return svg(k, "Cancer evolution: a model learned from treatment records across many patients proposes the next treatment step "
                  "for one patient, for the clinician to review. The work starts with lung cancer.", b)


# 6. Tracing artifacts ----------------------------------------------------
def scene(x, y, s, level, artifact):
    """One frame of a denoising run: noise fades and a simple scene appears."""
    out = f'<rect class="frame" x="{x}" y="{y}" width="{s}" height="{s}" rx="4"/>'
    out += f'<clipPath id="c{x}"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4"/></clipPath><g clip-path="url(#c{x})">'
    op = min(1, level * 1.2)
    out += f'<circle class="sun" cx="{x + s * .72}" cy="{y + s * .28}" r="{s * .12}" opacity="{op:.2f}"/>'
    out += f'<path class="hill" d="M{x},{y + s} L{x + s * .38},{y + s * .52} L{x + s * .62},{y + s * .74} L{x + s * .8},{y + s * .6} L{x + s},{y + s} z" opacity="{op:.2f}"/>'
    if artifact:
        out += f'<circle class="art" cx="{x + s * .3}" cy="{y + s * .3}" r="{s * .085}"/>'
    rnd = random.Random(int(x))
    for _ in range(int(70 * (1 - level))):
        out += f'<rect class="noise" x="{x + rnd.random() * (s - 3):.1f}" y="{y + rnd.random() * (s - 3):.1f}" width="3" height="3"/>'
    out += '</g>'
    return out


def fig_artifacts():
    k = "artifacts"
    s, gap, y = 58, 9, 40
    xs = [8 + i * (s + gap) for i in range(6)]
    levels = [0, .25, .45, .65, .85, 1]
    b = arrow(k, f"M{xs[0]},24 L{xs[-1] + s},24")
    b += text(210, 18, "denoising steps", cls="t2", size=10.5, anchor="middle")
    for i, (x, lv) in enumerate(zip(xs, levels)):
        b += scene(x, y, s, lv, artifact=i >= 3)
    b += text(xs[0] + s / 2, y + s + 14, "noise", cls="t2", size=10.5, anchor="middle")
    b += text(xs[-1] + s / 2, y + s + 14, "final image", cls="t2", size=10.5, anchor="middle")
    b += f'<rect class="hl" x="{xs[3] - 3}" y="{y - 3}" width="{s + 6}" height="{s + 6}" rx="6"/>'
    ax = xs[5] + s * .3
    tx = xs[3] + s * .3
    b += arrow(k, f"M{ax},{y + s + 22} C{ax},{y + s + 48} {tx},{y + s + 48} {tx},{y + s + 8}", accent=True, width=2)
    b += text((ax + tx) / 2, y + s + 58, "traced back to the step that added it", anchor="middle", size=10.5, weight=600)
    b += box(xs[2] - 6, 176, 2 * s + gap + 12 + s + gap, 50, ["the assumption made at that step"], sub="is found and corrected", size=11.5)
    return svg(k, "Tracing artifacts: across the denoising steps of a diffusion model, an artifact first appears at one step; "
                  "we trace the artifact in the final image back to that step and to the assumption made there, so it can be corrected.", b)


# 7. Acoustic treatment ----------------------------------------------------
def fig_acoustic():
    import math
    k = "acoustic"
    fx, fy, R = 210, 178, 150
    b = '<path class="tissue" d="M20,120 C80,104 340,104 400,120 L400,236 L20,236 z"/>'
    b += text(30, 226, "tissue", cls="t2", size=10.5)
    angs = [math.radians(a) for a in range(238, 303, 1)]
    pts = [(fx + R * math.cos(a), fy + R * math.sin(a)) for a in angs]
    # beams from the transducer face to the focal point
    for a in range(242, 300, 8):
        r = math.radians(a)
        px, py = fx + (R - 6) * math.cos(r), fy + (R - 6) * math.sin(r)
        b += f'<line class="beam" x1="{px:.1f}" y1="{py:.1f}" x2="{fx}" y2="{fy}"/>'
    b += '<path class="trans" d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>'
    b += text(fx, 18, "focused ultrasound transducer", anchor="middle", size=11.5, weight=600)
    b += '<path class="tumor" d="M196,172 C194,160 214,156 222,164 C232,170 228,186 216,190 C204,194 194,184 196,172 z"/>'
    b += f'<circle class="focus" cx="{fx}" cy="{fy}" r="3"/>'
    b += text(240, 176, "tumor at the focus", size=10.5, weight=600)
    b += text(392, 226, "treatment planned for each patient", cls="t2", size=10.5, anchor="end")
    return svg(k, "Acoustic treatment: a curved ultrasound transducer focuses its beams on a solid tumor inside the tissue, "
                  "with the treatment planned for each patient.", b)


# 8. Economics -------------------------------------------------------------
def fig_economics():
    k = "economics"
    x0, y0, x1, ytop = 48, 196, 410, 34
    b = arrow(k, f"M{x0},{y0} L{x1},{y0}") + arrow(k, f"M{x0},{y0} L{x0},{ytop - 8}")
    b += text(x1, y0 + 16, "time", cls="t2", size=10, anchor="end")
    b += f'<text class="t2" transform="translate(18,{(y0 + ytop) / 2}) rotate(-90)" text-anchor="middle" style="font-size:10px">state of the economy</text>'
    events = [(108, 120, ["new", "technology"]), (180, 150, ["new ways", "of life"]), (252, 96, ["regulation"]), (324, 78, ["government", "action"])]
    for x, _, lab in events:
        b += f'<line class="vline" x1="{x}" y1="{y0}" x2="{x}" y2="{ytop + 14}"/>'
        for i, t in enumerate(lab):
            b += text(x, ytop - 2 + i * 12 - (len(lab) - 1) * 12 + 12, t, size=10.5, anchor="middle", weight=600)
    # trajectory: the state moves toward a target that each intervention shifts
    s, target, pts = 168.0, 168.0, []
    ev = {x: t for x, t, _ in events}
    for x in range(x0, x1 - 4):
        if x in ev:
            target = ev[x]
        s += (target - s) * 0.06
        pts.append((x, s))
    b += '<path class="traj" d="M' + " L".join(f"{x},{y:.1f}" for x, y in pts) + '"/>'
    b += f'<line class="settle" x1="{events[-1][0]}" y1="78" x2="{x1 - 4}" y2="78"/>'
    b += text(x1 - 6, 70, "settled state", anchor="end", size=10, weight=600)
    b += text(x0 + 6, y0 + 32, "Interventions shift the state the economy converges to.", cls="t2", size=10.5)
    return svg(k, "Economics after generative AI: a plot of the state of the economy over time. New technology, new ways of life, "
                  "regulation, and government action each shift the state, and the economy converges to a settled state.", b)


FIGS = [fig_entire, fig_everyone, fig_ocean, fig_atoms, fig_cancer, fig_artifacts, fig_acoustic, fig_economics]

CSS = """
/* Project illustrations (figures.py). All colors come from the theme. */
.figbox{background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px;margin:0 0 16px}
.band.alt .figbox{background:var(--panel2)}
.fig{display:block;width:100%;height:auto}
.fig text{fill:var(--ink);font-family:Inter,system-ui,sans-serif}
.fig .t2{fill:var(--muted)}
.fig .bx{fill:var(--panel2);stroke:var(--muted);stroke-width:1.1}
.band.alt .fig .bx{fill:var(--bg)}
.fig .bxd{fill:none;stroke:var(--muted);stroke-width:1.1;stroke-dasharray:4 3}
.fig .bxa{fill:var(--panel2);stroke:var(--accent2);stroke-width:2}
.band.alt .fig .bxa{fill:var(--bg)}
.fig .ar{fill:none;stroke:var(--muted);stroke-width:1.4}
.fig .arA{fill:none;stroke:var(--accent2);stroke-width:1.8}
.fig .thin{fill:none;stroke:var(--muted);stroke-width:1.1;opacity:.45}
.fig .mk{fill:var(--muted)}
.fig .mka{fill:var(--accent2)}
.fig .edge{stroke:var(--muted);stroke-width:1;opacity:.7}
.fig .node{fill:var(--ink)}
.fig .db{fill:var(--panel);stroke:var(--muted);stroke-width:1.1}
.fig .lock{fill:var(--accent2)}
.fig .lockh{fill:none;stroke:var(--accent2);stroke-width:1.6}
.fig .sea{fill:var(--panel);stroke:var(--line)}
.fig .land{fill:var(--line)}
.fig .heat{fill:var(--accent2)}
.fig .route{fill:none;stroke:var(--ink);stroke-width:2}
.fig .route-old{fill:none;stroke:var(--muted);stroke-width:1.4;stroke-dasharray:5 4}
.fig .step{fill:var(--muted)}
.fig .check{fill:none;stroke:var(--accent2);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.fig .pt{fill:var(--muted)}
.fig .s1{fill:var(--ink)}
.fig .s2{fill:var(--muted)}
.fig .s3{fill:var(--panel2);stroke:var(--ink);stroke-width:1.4}
.fig .next{fill:var(--panel2);stroke:var(--accent2);stroke-width:2;stroke-dasharray:3 2}
.fig .frame{fill:var(--panel);stroke:var(--line)}
.fig .sun{fill:var(--muted)}
.fig .hill{fill:var(--muted);opacity:.8}
.fig .art{fill:var(--accent2)}
.fig .noise{fill:var(--ink);opacity:.55}
.fig .hl{fill:none;stroke:var(--accent2);stroke-width:2}
.fig .tissue{fill:var(--panel);stroke:var(--line)}
.fig .beam{stroke:var(--accent2);stroke-width:1;opacity:.45}
.fig .trans{fill:none;stroke:var(--ink);stroke-width:7;stroke-linecap:round}
.fig .tumor{fill:var(--muted);stroke:var(--ink);stroke-width:1.2;opacity:.9}
.fig .focus{fill:var(--accent2)}
.fig .vline{stroke:var(--line);stroke-width:1.2;stroke-dasharray:3 3}
.fig .traj{fill:none;stroke:var(--ink);stroke-width:2.2}
.fig .settle{stroke:var(--accent2);stroke-width:2;stroke-dasharray:6 4}
@media print{.figbox{break-inside:avoid}}
"""
