# Builds index.html (the Mathematics for AI course page) from the text below.
# Run: python3 build.py   (from this folder). Jekyll then wraps it in the site layout.
import html, json, pathlib
from outcomes import CLASSES, LABS as LAB_OUTCOMES
from course import outcomes, books, policies
from plan import *
e = html.escape
OUT = pathlib.Path(__file__).parent / "index.html"
EMAIL = "ssreehari@utep.edu"

facts = [("Course", "ECE 4390 / 5390 / 6390 · 3 credits"), ("Term", "Spring 2027"), ("Meets", "Tuesday and Thursday, 9:00 to 10:20 am"),
         ("Room", "Classroom Building C304"), ("Computer labs", "Engineering Building E319"), ("Instructor", "Prof. Suhas Sreehari"), ("Office", "Engineering Building E315"),
         ("Final exam", f"{FINAL_DAY:%B} {FINAL_DAY.day}, {FINAL_TIME}"), ("Office hours", "To be announced in the first week"), ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')]
sections = [("outcomes","Learning outcomes"),("prereq","Prerequisites"),("placement","Placement test"),("primers","Primers"),("syllabus","Syllabus"),("books","Reference books"),
            ("why","Why study mathematics"),("houses","Houses"),("classes","Classes"),("mimir-cup","Mímir Cup"),("system","The AI system"),("labs","Computer labs"),("trip","Field trip"),("homework","Homework"),("midterm","Midterm"),("final","Final project"),("policies","Policies")]

def soon(label="Posted soon"):
    return f'<span class="soon">{label}</span>'

# ---- Classes. The calendar, readings and due dates are in plan.py ---------------------------
# Topics and learning outcomes are in outcomes.py. To post material for a class, add it here by class number, for example
#   1: dict(notes="files/class-01-notes.pdf", slides="...", pset="...", extra="..."),
POSTED = {
}
# The same for the labs (manual, code), the midterm (exam, key) and the field trip (details).
LAB_POSTED = {1: dict(manual="files/lab-1/lab-1-manual.pdf", code="files/lab-1/lab-1-code.zip",
                       colab="https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/lab-1/lab-1.ipynb"), 2: dict(manual="", code=""), 3: dict(manual="", code=""), 4: dict(manual="", code="")}
MIDTERM_POSTED = dict(exam="", key="", exam2="", key2="")
TRIP_DETAILS = ""

MATERIALS = [("notes", "Lecture notes"), ("slides", "Slides"), ("pset", "Problem set"), ("extra", "Additional resources")]

def pill(name, link):
    return f'<a class="res" href="{e(link)}">{name}</a>' if link else f'<span class="res todo" title="Posted soon">{name}</span>'

HW_FILES = {4: ("files/homework/homework-4.pdf", "files/homework/class.csv")}     # assignment, data
def hw_pills(n):
    a, data = HW_FILES.get(n, ("", ""))
    return pill("Assignment", a) + (pill("Data (.csv)", data) if data else "")

meetings = calendar()

def when(week, d):
    return f'Week {week} · {d:%a}, {d:%b} {d.day}'

# Further reading, shown under a class.
READING = {
    17: [("Challenger O-ring data", "https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring", "23 flights, for logistic regression")],
    18: [("Personal Observations on the Reliability of the Shuttle", "https://www.nasa.gov/history/rogersrep/v2appf.htm", "Richard Feynman, 1986. NASA’s managers put the chance of losing a shuttle near 1 in 100,000, and working engineers put it near 1 in 100."),
         ("Report on the Challenger accident", "https://www.nasa.gov/history/rogersrep/genindex.htm", "the Rogers Commission, 1986")],
}

def before_class(k):
    """The reading before a class, with links, and what is due that day."""
    if k in FLIPPED:
        h = sum(m for m, *_ in FLIPPED[k]) / 60
        out = f'<span class="out read"><b>Before class:</b> <a href="files/flipped-classes.pdf#page={2 + list(FLIPPED).index(k)}">Reading guide</a>, about {h:.1f} hours. We discuss the reading and solve three problems in class.</span>'
    else:
        m, items = PRE[k]
        link = lambda t, s, u: (f'<a href="{e(u)}">{e(t)}</a>' if u else e(t)) + f', {e(s)}'
        out = f'<span class="out read"><b>Before class ({m} min):</b> ' + "; ".join(link(*x) for x in items) + '</span>'
    if k in OUTSIDE: out += f'<span class="out"><b>Outside:</b> {e(OUTSIDE[k])}</span>'
    due = [w for d, w in DUE if d == DAY[k]]
    if due: out += f'<span class="due">Due: {e(" and ".join(due).replace("and Project", "and project"))}{", 11:59 pm" if any("Homework" in w or "Lab" in w for w in due) else ""}</span>'
    return out

def row(chip, title, when_, pills, cls="", id_="", out="", reading=(), k=None):
    return (f'<li{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><span class="wk">{chip}</span>'
            f'<span class="nt"><span class="when">{when_}</span><span class="tp">{title}</span>{f'<span class="out">{e(out)}</span>' if out else ""}{before_class(k) if k else ""}{"".join(f'<span class="out read"><b>Further reading:</b> <a href="{u}">{e(t)}</a> ({e(m)})</span>' for t, u, m in reading)}</span><span class="mats">{pills}</span></li>')

# ---- Labs -----------------------------------------------------------------------------------
FIG = json.loads((pathlib.Path(__file__).parent / "lab_figures.json").read_text())
mi = lambda x: f"<mi>{x}</mi>"
mo = lambda x: f"<mo>{x}</mo>"
mn = lambda x: f"<mn>{x}</mn>"
sub = lambda a, b: f"<msub>{a}{b}</msub>"
frac = lambda a, b: f"<mfrac><mrow>{a}</mrow><mrow>{b}</mrow></mfrac>"
par = lambda x: f'<mrow><mo stretchy="false" lspace="0" rspace="0">(</mo>{x}<mo stretchy="false" lspace="0" rspace="0">)</mo></mrow>'
big = lambda x: f'<mrow><mo lspace="0.1em" rspace="0">(</mo>{x}<mo lspace="0" rspace="0">)</mo></mrow>'
dv = '<mi mathvariant="normal">Δ</mi><mi>v</mi>'
math = lambda x: f'<math display="block">{x}</math>'
inline = lambda x: f'<math>{x}</math>'
xb = '<mi>𝐱</mi>'
fb = '<mi>𝐟</mi>'
yb = '<mi>𝐲</mi>'
ph = '<mover accent="true"><mi>p</mi><mo>^</mo></mover>'
ve, m0, m1 = sub(mi("v"), mi("e")), sub(mi("m"), mn(0)), sub(mi("m"), mn(1))
tf = mi("T")

DATA_AVA = ("Altitude, speed, and acceleration of STS-121", "NASA classroom data, every 20 seconds", "https://education.ti.com/-/media/215A0BAA7A864DADA204067D85E903F5")
DATA_M = ("Mass of STS-121 in the first two minutes", "NASA classroom data, every 10 seconds", "https://education.ti.com/-/media/1BF9ACBDE60F49A9ADCFB829634B37E8")

LABS = {
 1: dict(title="The mass and speed of the shuttle", math_="Logarithms, the rocket equation, least squares, residuals",
   text=["NASA has published the mass, speed, and acceleration of the shuttle during its climb. We fit a straight line to the mass over the first two minutes. The line looks like a good fit, but the residuals show a clear pattern, because the boosters burn unevenly.",
         "After the boosters separate, we plot the reciprocal of the acceleration against time and get a straight line. From its slope, we find the exhaust velocity of the main engines. With the rocket equation, we then calculate the speed that the engines could have added. The shuttle gained less, and we account for the difference."],
   eq=math(f'{dv}{mo("=")}{ve}<mspace width="0.17em"/><mi>ln</mi>{big(frac(m0, m1))}'),
   key=f'The speed we gain is denoted by {inline(dv)}, and the exhaust velocity is denoted by {inline(ve)}. The masses before and after the burn are denoted by {inline(m0)} and {inline(m1)}.',
   q='Is the engine failing, or only its sensors?', plain='We put every temperature and acceleration reading into one neural network, with no information about the shuttle.',
   bot='We give it 20 flights with the right answers, and we ask about 40 others.',
   ours='We give the network one thing, the difference between the acceleration we read and the one we expect from our line. Then we remove one input at a time to find the reason for the improvement.',
   start="NASA's data tables and a simple neural network", turn="Your notebook, with the exhaust velocity and its uncertainty, the speed lost, and the test results of your networks, and one page that explains the results",
   figs=("1a", "1b"), cap="NASA's data for STS-121 (circles) and the lines we fit to them.",
   res=[DATA_AVA, DATA_M, ("Ideal rocket equation", "NASA Glenn Research Center. You will find the derivation here.", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/")]),
 2: dict(title="Simulating the ascent", math_="Vectors, rotations, differential equations, limits, and convergence",
   text=["We draw the thrust, the drag, and the gravity on the shuttle as vectors. We add them up and write a differential equation for the motion. Then we solve it in small time steps. The pitch schedule, which is the angle of the thrust at each moment of the flight, is given.",
         "We reduce the time step until the answer stops changing. Then we compare the altitude and the speed with the flight data."],
   eq=math(f'{xb}{par(mi("t")+mo("+")+mi("h"))}{mo("≈")}{xb}{par(mi("t"))}{mo("+")}{mi("h")}{fb}{par(mi("t")+mo(",")+xb+par(mi("t")))}'),
   key=f'The position, velocity, and mass at time {inline(mi("t"))} are denoted by {inline(xb)}. Their rates of change are denoted by {inline(fb)}, and the time step is denoted by {inline(mi("h"))}.',
   q='An engine stops during the climb. Where will the shuttle be at 500 seconds?', plain='We train one neural network on simulated flights. It gets the pitch angles, the time of the failure, the thrust, and the wind, and it predicts the altitude and the speed.',
   bot='We give it the pitch angles and the time of the failure for ten flights, and we ask for the altitude and the speed.',
   ours='We solve our differential equation. We need no training flights. We can also use the simulator to make 20,000 failed flights, and train the network from Lab 1 on them.',
   start="The mass model and exhaust velocity from Lab 1", turn="Your simulator, within 5 km of the measured altitude of STS-121, a plot of your error against the time step, and the network you trained on your own flights",
   figs=("2a", "2b"), cap="Our simulated ascent (line) and the flight data (circles). We stay within 3.3 km of the measured altitude.",
   res=[DATA_AVA, ("Earth atmosphere model, metric units", "NASA Glenn Research Center. We take the air density from here.", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/earth-atmosphere-equation-metric/"),
        ("Neural Ordinary Differential Equations", "Chen, Rubanova, Bettencourt, and Duvenaud, 2018. They use the same equation as a neural network.", "https://arxiv.org/abs/1806.07366")]),
 3: dict(title="Choosing the path to orbit", math_="Gradients, the chain rule, constrained optimization, Lagrange multipliers",
   text=["In this lab, we choose the pitch schedule. We want the largest possible mass at engine cutoff, because we can then carry more payload. The climb must end level at 105 km, with the dynamic pressure at or below 31 kPa throughout.",
         "The gradient tells us how much the final mass changes with each pitch angle. We compute it by applying the chain rule through every time step of the simulator. The same calculation is used to train neural networks, where it is called backpropagation."],
   eq=math(f'<munder><mi>max</mi><mi>θ</mi></munder><mspace width="0.3em"/>{mi("m")}{par(tf)}') + '<p class="st">subject to</p>'
      + '<div class="cons">' + inline(f'{mi("q")}{par(mi("t"))}{mo("≤")}{mn(31)}<mspace width="0.25em"/><mtext>kPa</mtext>')
      + inline(f'{mi("z")}{par(tf)}{mo("=")}{mn(105)}<mspace width="0.25em"/><mtext>km</mtext>')
      + inline(f'<msup>{mi("z")}<mo>′</mo></msup>{par(tf)}{mo("=")}{mn(0)}') + '</div>',
   key=f'The pitch angles are denoted by {inline(mi("θ"))}, and the time of engine cutoff is denoted by {inline(tf)}. The mass is {inline(mi("m"))}, the dynamic pressure is {inline(mi("q"))}, the altitude is {inline(mi("z"))}, and the climb rate is {inline("<msup><mi>z</mi><mo>′</mo></msup>")}.',
   q='Which pitch angles bring us to orbit with the most mass left, within every limit?', plain='We train one neural network on flights with random pitch angles. Then we search for the angles that are best according to the network.',
   bot='We explain the limits and ask for a list of 15 pitch angles.',
   ours='We follow the gradient, and we use Lagrange multipliers to keep to the limits. Then we shut down one engine and find a new path for two.',
   start="The simulator from Lab 2", turn="Your pitch schedule within every limit, your new path for two engines, and a paragraph on which limit costs us the most mass, based on the Lagrange multipliers",
   figs=("3a", "3b"), cap="With our first guess, we end at 182 km with 142.5 tonnes left. With the path we choose, we end at 105 km with 147.9 tonnes left.",
   res=[("An Introduction to Trajectory Optimization", "Matthew Kelly, SIAM Review, 2017, free to read", "https://epubs.siam.org/doi/10.1137/16M1062569"),
        ("Automatic differentiation in machine learning: a survey", "Baydin, Pearlmutter, Radul, and Siskind", "https://arxiv.org/abs/1502.05767"),
        ("Reference Mission 3B Ascent Trajectory", "A NASA planning document from 1975. We take the pressure limit from here.", "https://ntrs.nasa.gov/api/citations/19760020214/downloads/19760020214.pdf")]),
 4: dict(title="Deciding under uncertainty", math_="Random variables, Bayes' theorem, confidence intervals, logistic regression, reinforcement learning",
   text=["We add random errors to the thrust, the drag, and the wind, and we simulate the launch 2,000 times. To steer, we compare the position with the planned path and correct the pitch. We use reinforcement learning to choose the size of the correction, and we report the probability of reaching orbit with a confidence interval.",
         "Next, we replace the neural network with Bayes' theorem. We start with even odds between a failing engine (E) and failed sensors (S), and we update the odds after every reading. We also set a threshold for shutting an engine down, because it is worse to keep a failing engine than to shut down a good one.",
         "In the last part, we study the launch of January 28, 1986, in which Challenger and its seven astronauts were lost. The forecast was 31°F, and NASA had never launched the shuttle below 53°F. We use the O-ring records from 23 earlier flights to estimate the risk at 31°F, and we discuss how far the estimate can be trusted."],
   eq=math(f'<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")+mo("∣")+yb), mi("P")+par(mi("S")+mo("∣")+yb))}{mo("=")}<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")), mi("P")+par(mi("S")))}{mo("+")}<munder><mo movablelimits="false">∑</mo><mi>k</mi></munder><mi>ln</mi><mspace width="0.17em"/>{frac(mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("E")), mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("S")))}'),
   key=f'The readings are denoted by {inline(yb)}, and the reading at step {inline(mi("k"))} is denoted by {inline(sub(mi("y"),mi("k")))}. On the left, we have the logarithm of the odds that the engine is failing. On the right, we start with the odds we believed before the readings, and we add one term for each reading.',
   q='One engine has stopped, and the wind and the thrust are off. Can we still reach orbit?', plain='We train one neural network with reinforcement learning. It gets every reading and sets the pitch angle itself.',
   bot='We ask how likely it is that the engine is failing, and we check how often it is right when it says it is 90% sure. We also ask for a pitch angle for every 30 seconds of the climb.',
   ours="We use Bayes' theorem for the engine, which gives us a probability. To steer, we compare our altitude and climb rate with the path from Lab 3, and we learn only two numbers, which are how strongly we correct each one.",
   start="The simulator from Lab 2 and the paths from Lab 3", turn="Your complete AI with its test results, and a two-page answer to the O-ring question with a confidence interval on every probability",
   figs=("4a", "4b"), cap="Altitude in 40 of our 2,000 simulated flights. We count a flight as a success if we end nearly level, within 5 km of 105 km, with the dynamic pressure below 34 kPa.",
   res=[("Challenger O-ring data", "UCI Machine Learning Repository, 23 flights", "https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring"),
        ("Personal Observations on the Reliability of the Shuttle", "Richard Feynman, Appendix F of the Rogers Commission report, 1986", "https://www.nasa.gov/history/rogersrep/v2appf.htm"),
        ("Report on the Challenger accident", "Rogers Commission, 1986", "https://www.nasa.gov/history/rogersrep/genindex.htm"),
        ("Reinforcement Learning: An Introduction, chapter 13", "Sutton and Barto's chapter on policy gradients (free PDF)", "http://incompleteideas.net/book/the-book-2nd.html")]),
}

# ---- Schedule rows: each block ends with its lab ---------------------------------------------
blocks, cur, k, lab_when, midterm_day = [], [], 0, {}, None
prev = None
for week, d in meetings:
    if prev and prev < BREAK[0] <= d:
        brk = f'<p class="gap">Spring break, March {BREAK[0].day} to {BREAK[1].day}</p>'
        if cur:
            blocks.append(cur); cur = []
        blocks.append(brk)
    prev = d
    if k == MIDTERM_AFTER and midterm_day is None:
        midterm_day = d
        cur.append(row('<b class="chip line">Midterm</b>', '<a href="#midterm">First midterm</a>', when(week, d),
                       pill("Exam", MIDTERM_POSTED["exam"]) + pill("Solutions", MIDTERM_POSTED["key"]), "special"))
        continue
    k += 1
    if k in LAB_AT:
        n = LAB_AT[k]; lab_when[n] = (k, d)
        cur.append(row(f'<b class="chip">Lab {n}</b>', f'<a href="#lab-{n}">{e(LABS[n]["title"])}</a>', f'Class {k} · {when(week, d)} · Engineering Building E319',
                       pill("Manual", LAB_POSTED[n]["manual"]) + pill("Skeleton code", LAB_POSTED[n]["code"]) + pill("Related resources", f"#lab-{n}-resources"), "special", f"class-{k}", LAB_OUTCOMES[n], k=k))
        blocks.append(cur); cur = []
        if k == TRIP_AFTER:
            blocks.append([row('<b class="chip line">Field trip</b>', "<a href=\"#trip\">Blue Origin's Launch Site One</a>", "Extra session · a weekend after Class 20", pill("Trip details", TRIP_DETAILS), "special")])
    elif k == CUP:
        cur.append(row(f'Class {k}<span class="fl"><b class="chip">Mímir Cup</b></span>', '<a href="/teaching/math-for-ai/mimir-cup/">Mímir Cup</a>', when(week, d) + " · coffee at 8:30 am, pizza afterward · open to the public", "", "special", f"class-{k}", CLASSES[k][1], k=k))
    else:
        c = POSTED.get(k, {})
        topic, out = CLASSES[k]
        cur.append(row(f"Class {k}" + ('<span class="fl"><b class="chip line">Flipped</b></span>' if k in FLIPPED else ""), e(topic), when(week, d), "".join(pill(n, c.get(f, "")) for f, n in MATERIALS), id_=f"class-{k}", out=out, reading=READING.get(k, ()), k=k))
    for n, (t, c, a, due) in HW.items():
        if a == d:
            cur.append(row(f'<b class="chip">HW {n}</b>', f'<a href="#homework">Homework {n}: {e(t)}</a>', f"Assigned {a:%a}, {short_date(a)} · due {due:%a}, {short_date(due)}, 11:59 pm", hw_pills(n), "special hw", f"hw-{n}"))
    if d == MIDTERM2:
        cur.append(row('<b class="chip line">Midterm</b>', '<a href="#midterm">Second midterm</a>', f"{when(week, d)} · {MIDTERM2_TIME}",
                       pill("Exam", MIDTERM_POSTED["exam2"]) + pill("Solutions", MIDTERM_POSTED["key2"]), "special"))
if cur:
    blocks.append(cur)
assert k == 29 and midterm_day
class_rows = "\n".join(b if isinstance(b, str) else f'<ul class="slots classes">{"".join(b)}</ul>' for b in blocks)

def lab_card(n):
    L = LABS[n]; k, d = lab_when[n]
    paras = "".join(f"<p>{e(t)}</p>" for t in L["text"])
    res = "".join(f'<li><a href="{e(u)}">{e(t)}</a><span>{e(m)}</span></li>' for t, m, u in L["res"])
    return f"""<article class="lab" id="lab-{n}">
<div class="lab-text">
<p class="lab-when"><b class="chip">Lab {n}</b> Class {k} · {long_date(d)} · Engineering Building E319</p>
<h3>{e(L["title"])}</h3>
{paras}
<div class="eq">{L["eq"]}<p>{L["key"]}</p></div>
<dl class="lab-facts"><div><dt>Outcome</dt><dd>{e(LAB_OUTCOMES[n])}</dd></div><div><dt>Mathematics</dt><dd>{e(L["math_"])}</dd></div><div><dt>Question</dt><dd>{e(L["q"])}</dd></div><div><dt>Plain AI</dt><dd>{e(L["plain"])}</dd></div><div><dt>A chatbot</dt><dd>{e(L["bot"])}</dd></div><div><dt>AI + math</dt><dd>{e(L["ours"])}</dd></div><div><dt>Starts from</dt><dd>{e(L["start"])}</dd></div><div><dt>You turn in</dt><dd>{e(L["turn"])}</dd></div><div><dt>Due</dt><dd>{long_date(LAB_DUE[n])}</dd></div></dl>
<div class="mats">{pill("Manual", LAB_POSTED[n]["manual"])}{pill("Skeleton code", LAB_POSTED[n]["code"])}{pill("Open in Colab", LAB_POSTED[n]["colab"]) if LAB_POSTED[n].get("colab") else ""}</div>
</div>
<div class="lab-side">
<figure>{FIG[L["figs"][0]]}{FIG[L["figs"][1]]}<figcaption>{e(L["cap"])}</figcaption></figure>
<div class="lab-res" id="lab-{n}-resources"><h4>Related resources</h4><ul>{res}</ul></div>
</div>
</article>"""

lab_cards = "\n".join(lab_card(n) for n in LABS)

hw_rows = "".join(f'<li><span class="wk">HW {n}</span><span class="nt"><span class="when">Classes {c} · assigned {short_date(a)}, due {long_date(b)}</span><span class="tp">{e(t)}</span></span>'
    + (f'<a class="res" href="{HW_FILES[n][0]}">Assignment</a><a class="res" href="{HW_FILES[n][1]}">Data (.csv)</a>' if n in HW_FILES else soon("Assignment soon")) + '</li>' for n, (t, c, a, b) in HW.items())
HGOD = {"raven": "odin", "wolf": "tyr", "serpent": "loki", "boar": "freya"}
house_cards = "".join(f'<a class="house" href="/teaching/math-for-ai/houses/{HGOD[f]}/"><img src="files/houses/{f}.png" width="660" height="726" alt="The emblem of the house {n}, the head of a {f} on a shield" loading="lazy"><span class="hcap"><b>{n}</b><span>{WORDS[f][0]}</span><i lang="non">{WORDS[f][1]}</i></span></a>' for f, (n, a, b, c) in HOUSES.items())
grade_rows = "".join(f'<li><span class="wk">{w} point{"s" if w > 1 else ""}</span><span class="nt"><span class="tp">{e(t)}</span><span class="out">{e(m)}</span></span></li>' for t, w, m in GRADES)
fl_rows = "".join(f'<li><span class="wk">Class {k}</span><span class="nt"><span class="when">{long_date(DAY[k])}</span><span class="tp">{e(FLIPPED_WHAT[k])}</span></span><a class="res" href="files/flipped-classes.pdf#page={2 + n}">Reading guide</a></li>' for n, k in enumerate(FLIPPED))

page = f'''---
layout: default
title: Mathematics for Artificial Intelligence
description: Mathematics for Artificial Intelligence (ECE 4390/5390/6390), Spring 2027, The University of Texas at El Paso. Prof. Suhas Sreehari.
permalink: /teaching/math-for-ai/
kicker: '<a href="/teaching/">Teaching</a> · ECE 4390 / 5390 / 6390 · Spring 2027'
heading: "Mathematics for Artificial Intelligence"
lead: "This course covers the mathematics behind modern AI, from classical machine learning and deep learning to reinforcement learning, language models, and world models. By the end of the semester, you should be able to follow the equations in a research paper, and to write and test equations of your own."
---
<style>
main .facts{{margin-top:0;display:flex;flex-wrap:wrap;gap:1px;background:var(--border-color);border:1px solid var(--border-color);border-radius:12px;overflow:hidden;margin:26px 0 22px}}
main .facts div{{flex:1 1 190px;background:var(--panel2);padding:12px 14px}}
main .facts dt{{font-size:.8em;color:var(--text-light)}}
main .facts dd{{margin:0;font-weight:500;color:var(--primary-color)}}
main .quick{{display:flex;flex-wrap:wrap;gap:10px;margin:0;max-width:none}}
main .quick .btn{{display:inline-flex;align-items:center;min-height:44px;padding:8px 20px;border:1px solid var(--accent-color);border-radius:999px;background:var(--accent-color);color:var(--accent-ink);font-weight:600;text-decoration:none}}
main .quick .btn.ghost{{background:transparent;color:var(--link-color)}}
main .jump{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}}
main .jump a{{display:inline-flex;align-items:center;min-height:36px;padding:4px 12px;border:1px solid var(--border-color);border-radius:999px;color:var(--text-color);text-decoration:none;font-size:.88em;font-weight:500}}
main .jump a:hover{{border-color:var(--highlight-line);background:var(--highlight);color:var(--link-color)}}
main ol.outcomes{{counter-reset:o;list-style:none;margin:0;padding:0;display:grid;gap:10px}}
main ol.outcomes li{{counter-increment:o;background:var(--bg-light);border:1px solid var(--border-color);border-radius:10px;padding:13px 16px 13px 54px;position:relative;margin:0}}
main ol.outcomes li::before{{content:counter(o);position:absolute;left:15px;top:12px;width:26px;height:26px;border-radius:50%;background:var(--accent-color);color:var(--accent-ink);font:700 13px/26px Montserrat,sans-serif;text-align:center}}
main .two{{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
main .card{{background:var(--bg-light);border:1px solid var(--border-color);border-radius:12px;padding:18px 20px}}
main .card h3{{margin-top:0}}
main .card p:last-child{{margin-bottom:0}}
main .empty{{border:2px dashed var(--border-color);border-radius:12px;padding:30px 20px;text-align:center;color:var(--text-light)}}
main .books{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}}
main .books .card{{display:flex;flex-direction:column;gap:5px}}
main .books .t{{font-weight:600;color:var(--primary-color)}}
main .books a.t{{color:var(--link-color)}}
main .books .m{{color:var(--text-light);font-size:.85em}}
main .books .main{{border-color:var(--highlight-line);background:var(--highlight)}}
main ul.slots{{list-style:none;margin:0;padding:0;border:1px solid var(--border-color);border-radius:12px;overflow:hidden;display:grid;gap:1px;background:var(--border-color)}}
main ul.slots li{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:11px 16px;background:var(--bg-light);margin:0}}
main>p.gap,main .gap{{max-width:none;margin:14px 0;text-align:center;font-size:.88em;color:var(--text-light)}}
main ul.slots{{max-width:none}}
main ul.slots.classes{{margin:0 0 14px}}
main ul.slots.classes li{{flex-wrap:nowrap}}
main .classes .wk{{min-width:92px}}
main .classes .nt{{display:flex;flex-direction:column;gap:1px;min-width:0}}
main .slots .when,main .slots .tp,main .slots .out{{display:block}}
main .slots .when{{font-size:.8em;font-weight:400;color:var(--text-light)}}
main .slots .tp{{font-weight:600}}
main .slots .out{{font-size:.88em;font-weight:400;line-height:1.5;color:var(--text-color);margin-top:2px;max-width:62ch}}
main .classes .read{{color:var(--text-light)}}
main .classes .special .nt{{font-weight:600}}
main .classes .special .nt a{{color:var(--primary-color);text-decoration-color:var(--link-color)}}
main .chip{{display:inline-block;font:700 13px/1.3 Montserrat,sans-serif;padding:4px 10px;border-radius:7px;background:var(--accent-color);color:var(--accent-ink);border:1px solid var(--accent-color);white-space:nowrap}}
main .chip.line{{background:transparent;color:var(--link-color);border-color:var(--link-color)}}
main .mats{{display:flex;flex-wrap:wrap;gap:6px}}
main .classes .mats{{justify-content:flex-end;flex:0 0 274px}}
main ul.slots.classes li{{align-items:flex-start}}
main .classes .wk{{padding-top:1px}}
main .res{{display:inline-flex;align-items:center;min-height:30px;padding:3px 11px;border-radius:999px;font-size:.82em;font-weight:500;text-decoration:none;border:1px solid var(--accent-color);color:var(--link-color)}}
main a.res:hover{{background:var(--accent-color);color:var(--accent-ink)}}
main .res.todo{{border:1px dashed color-mix(in srgb,var(--text-light) 42%,transparent);color:var(--text-light)}}
main .why{{display:grid;grid-template-columns:230px minmax(0,1fr);gap:28px;align-items:center;margin:14px 0 30px}}
main .why img{{display:block;width:100%;height:auto;border:1px solid var(--border-color);border-radius:8px;background:#fff}}
main .why .mats{{margin-top:4px}}
@media (max-width:760px){{main .why{{grid-template-columns:minmax(0,1fr);gap:18px}} main .why>a{{max-width:260px}}}}
main .tr{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:center;padding:9px 0;border-top:1px solid var(--border-color)}}
main .tr.th{{border-top:0;padding-top:0;font-size:.86em;font-weight:600;color:var(--text-light)}}
main .tl strong{{display:block;font-weight:600}} main .tl small{{display:block;font-size:.84em;color:var(--text-light)}}
main .bar{{display:flex;align-items:center;gap:9px}} main .bar i{{display:block;height:16px;border-radius:3px;min-width:3px;flex:none}} main .bar b{{font-size:.9em;font-weight:600;font-variant-numeric:tabular-nums}}
main .bar.ob i{{background:var(--accent-color)}} main .bar.dx i{{background:#D7E6F7;box-shadow:inset 0 0 0 1px #0D5EAF}}
main ol.rules{{margin:0 0 1.1em;padding-left:1.3em;display:grid;gap:7px}}
main .labs{{display:grid;gap:22px;margin-top:22px}}
main .lab{{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,1fr);gap:30px;background:var(--bg-light);border:1px solid var(--border-color);border-radius:14px;padding:26px 28px;scroll-margin-top:84px}}
main .lab-when{{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:.88em;color:var(--text-light)}}
main .lab h3{{margin:0 0 .5em;font-size:1.35em}}
main .eq{{margin:4px 0 18px;padding:16px 18px 14px;border:1px solid var(--border-color);border-radius:10px;background:var(--bg-color)}}
main .eq math[display=block]{{font-size:1.28em;margin:0 0 10px;color:var(--primary-color);overflow-x:auto;overflow-y:hidden}}
main .eq p{{margin:0;font-size:.88em;color:var(--text-light)}}
main .cons{{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 26px;margin:0 0 12px;font-size:1.2em;color:var(--primary-color)}}
main .eq p.st{{margin:-2px 0 8px;text-align:center}}
main .lab-facts{{display:grid;gap:9px;margin:0 0 18px}}
main .lab-facts div{{display:grid;grid-template-columns:104px minmax(0,1fr);gap:12px}}
main .lab-facts dt{{font-weight:600;font-size:.88em;line-height:1.75;color:var(--link-color)}}
main .lab-facts dd{{margin:0;font-size:.95em}}
main .lab figure{{margin:0;padding:12px 12px 10px;border:1px solid var(--border-color);border-radius:10px;background:var(--bg-color)}}
main .lab figure svg{{display:block;width:100%;height:auto;margin-bottom:8px}}
main .lab figcaption{{margin:4px 0 0;font-size:.84em;line-height:1.5;color:var(--text-light)}}
main .lab svg text{{font-family:Inter,system-ui,sans-serif;fill:var(--text-light);font-size:12px}}
main .lab svg .ft{{font-weight:600;font-size:13px;fill:var(--primary-color)}}
main .lab svg .lb{{fill:var(--text-light);font-size:12.5px}}
main .lab svg .bl{{fill:var(--link-color);font-weight:600}}
main .lab svg path{{fill:none;stroke-linejoin:round}}
main .lab svg .cv{{stroke:var(--link-color);stroke-width:2.4}}
main .lab svg .cg{{stroke:var(--text-light);stroke-width:1.8;stroke-dasharray:5 4}}
main .lab svg .cs{{stroke:var(--link-color);stroke-width:1;opacity:.42}}
main .lab svg .dt{{fill:var(--bg-color);stroke:var(--primary-color);stroke-width:1.5}}
main .lab svg .grid{{stroke:var(--border-color);stroke-width:1}}
main .lab svg .lim{{stroke:var(--primary-color);stroke-width:1.2;stroke-dasharray:2 3}}
main .lab svg .band{{fill:#D7E6F7;opacity:.85}}
html[data-theme="dark"] main .lab svg .band{{opacity:.28}}
main .lab-res{{margin-top:18px;scroll-margin-top:90px}}
main .lab-res h4{{margin:0 0 8px;font:700 1em Montserrat,sans-serif;color:var(--primary-color)}}
main .lab-res ul{{list-style:none;margin:0;padding:0;display:grid;gap:9px}}
main .lab-res li{{margin:0;line-height:1.4;font-size:.95em}}
main .lab-res li span{{display:block;font-size:.88em;color:var(--text-light)}}
@media (max-width:860px){{main .lab{{grid-template-columns:minmax(0,1fr);gap:20px;padding:20px 18px}}}}
@media (max-width:760px){{main .tr{{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4px 14px}} main .tr .tl{{grid-column:1/-1}} main ul.slots.classes li{{flex-wrap:wrap}} main .classes .wk{{flex-basis:100%}} main .classes .nt{{flex-basis:100%}} main .classes .mats{{justify-content:flex-start;flex-basis:100%}} main .lab-facts div{{grid-template-columns:minmax(0,1fr);gap:0}} main .eq math[display=block]{{font-size:1.08em}} main #lab-4 .eq{{padding-left:10px;padding-right:10px}} main #lab-4 .eq math[display=block]{{font-size:.9em}}}}
@media print{{main .lab{{break-inside:avoid}}}}
main .wk{{font:700 .85em Montserrat,sans-serif;color:var(--link-color);min-width:60px}}
main .nt{{flex:1 1 150px;color:var(--primary-color)}}
main .soon{{font-size:.8em;color:var(--text-light);border:1px solid var(--border-color);border-radius:999px;padding:2px 10px}}
main dl.pol{{display:grid;gap:10px;margin:0}}
main .due{{display:block;width:fit-content;max-width:100%;justify-self:start;align-self:flex-start;margin-top:6px;padding:2px 9px;border-radius:6px;background:#D7E6F7;color:#1C1D20;font-size:.86em;font-weight:600}}
main .wk .chip.line{{font-size:.9em}} main .classes .wk .fl{{display:block;margin-top:6px}}
main dl.pol div{{background:var(--bg-light);border:1px solid var(--border-color);border-radius:10px;padding:14px 18px}}
main dl.pol dt{{font:700 1em Montserrat,sans-serif;color:var(--primary-color);margin-bottom:3px}}
main dl.pol dd{{margin:0}}
main .houses{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:18px 0 26px}}
main .house{{text-decoration:none;color:inherit;display:flex;flex-direction:column;margin:0}}
main .house img{{display:block;width:100%;height:auto}}
main .house .hcap{{flex:1;margin:0;padding:9px 8px 11px;text-align:center;font-size:.84em;line-height:1.4}}
main .cuprow{{display:grid;grid-template-columns:230px minmax(0,1fr);gap:28px;align-items:center;margin:0 0 22px}}
main .cuprow img{{display:block;width:100%;height:auto}}
main .cuprow p:last-child{{margin-bottom:0}}
@media (max-width:760px){{main .cuprow{{grid-template-columns:minmax(0,1fr);gap:16px}} main .cuprow img{{max-width:220px}}}}
main .tee{{display:block;width:100%;max-width:680px;height:auto;border-radius:12px;margin-top:16px}}
main .house .hcap span{{display:block;font-size:1.06em}}
main .house .hcap i{{display:block;font-size:.92em;opacity:.86}}
main .house b{{display:block;font:700 1.12em Montserrat,sans-serif}}
main .slots .tp a{{color:var(--primary-color);text-decoration-color:var(--link-color)}}
@media (max-width:760px){{main .houses{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
main .cup .wk,main .rounds .wk{{flex:none;min-width:84px}} #houses~.slots .wk{{flex:none}}
#grading+.slots .wk{{flex:none;min-width:66px}}
</style>

<p class="quick"><a class="btn" href="files/syllabus.pdf">Syllabus (PDF)</a><a class="btn ghost" href="#classes">Class schedule</a><a class="btn ghost" href="#homework">Homework</a></p>

<dl class="facts">{"".join(f'<div><dt>{e(k)}</dt><dd>{v if "<a " in v else e(v)}</dd></div>' for k, v in facts)}</dl>

<nav class="jump" aria-label="Course sections">{"".join(f'<a href="#{i}">{e(n)}</a>' for i, n in sections)}</nav>

<h2 id="outcomes">Learning outcomes</h2>
<p>After completing this course, you will be able to:</p>
<ol class="outcomes">{"".join(f"<li>{e(o)}</li>" for o in outcomes)}</ol>

<h2 id="prereq">Prerequisites</h2>
<div class="two">
<div class="card"><h3>What you need</h3><p>Calculus II and one programming course in any language. A course in linear algebra is useful but not required. You also need a laptop that runs Python 3 with NumPy, Matplotlib, Seaborn, and PyTorch, or access to Google Colab.</p></div>
<div class="card"><h3>Who the course is for</h3><p>ECE 4390 is for upper-level undergraduates, and ECE 5390 and 6390 are for graduate students. The course counts as an ECE elective. Students from computer science and the physical sciences are welcome.</p></div>
</div>

<h2 id="placement">Placement test</h2>
<p>Please take a 20-minute placement test before Class 1. It has 15 questions, four on the background you need and eleven on topics from the course. Many students will not have seen the course topics before, and you can mark those questions as not yet learned.</p>
<p><mark>You receive one point toward your grade for taking the test before Class 1, whatever your result.</mark> If you register after the first class, please take it within a week. You will receive your results by topic, so that you know what to review. I will also use them to plan the first weeks. You will take the same test at the end of the semester, to measure what you have learned.</p>
<ul class="slots">
<li><span class="wk">Before</span><span class="nt">Placement test, 20 minutes, without notes, a calculator, or AI</span>{soon("On Blackboard before Class 1")}</li>
<li><span class="wk">After</span><span class="nt">The same test, under the same conditions</span>{soon("At the end of the semester")}</li>
</ul>

<h2 id="primers">Primers</h2>
<p>These primers are for students who are new to Python or LaTeX. Each one includes practice problems with answers and a two-page cheat sheet.</p>
<div class="two">
<div class="card"><h3>Python for beginners</h3><p>Python from the first line of code to matrices, data files, and plots with Seaborn, with sections on common pitfalls, debugging, and coding style. You need this material for the computer labs.</p><div class="mats"><a class="res" href="files/primers/python-primer.pdf">Primer</a><a class="res" href="files/primers/python-primer.pdf#page=39">Cheat sheet</a><a class="res" href="files/primers/python-primer.ipynb" download>Practice notebook</a><a class="res" href="https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/primers/python-primer.ipynb">Open in Colab</a></div></div>
<div class="card"><h3>LaTeX for beginners</h3><p>Reports with equations, tables, figures, and references, and slides with the CICI Slides theme. The starter files are suitable for homework.</p><div class="mats"><a class="res" href="files/primers/latex-primer.pdf">Primer</a><a class="res" href="files/primers/latex-primer.pdf#page=24">Cheat sheet</a><a class="res" href="files/primers/latex-starter.zip">Starter files</a><a class="res" href="/assets/resources/cici-slides-v2.2.zip">Slide theme</a><a class="res" href="/assets/resources/cici-slides-manual.pdf">Slides manual</a></div></div>
</div>

<h2 id="syllabus">Syllabus</h2>
<p>The syllabus has the schedule, the reading before every class, the due dates, the grading, and the policies.</p>
<div class="mats"><a class="res" href="files/syllabus.pdf">Syllabus (PDF)</a></div>
<h3 id="grading">Grading</h3>
<ul class="slots">{grade_rows}</ul>
<p style="margin-top:12px">The total is 100 points. The letter grades are {SCALE}. You can also earn up to {BONUS_MAX} <a href="#bonus">bonus points</a> in the Mímir Cup, which I add after any curve.</p>

<h2 id="books">Reference books</h2>
<p><mark>You do not need to buy a textbook.</mark> The main reading is a set of draft chapters from my book. The other books are for reference, and all of them except Strang's are free online.</p>
<div class="books">{"".join(f'<div class="card{" main" if i == 0 else ""}">' + (f'<a class="t" href="{u}">{e(t)}</a>' if u else f'<span class="t">{e(t)}</span>') + f'<span class="m">{e(m)}</span><span>{e(d)}</span></div>' for i, (t, m, d, u) in enumerate(books))}</div>

<h2 id="why">Why study mathematics in the age of AI</h2>
<div class="why">
<a href="files/why-study-mathematics.pdf"><img src="files/why-study-mathematics.png" width="850" height="1100" alt="The one-page report, Why study mathematics in the age of AI"></a>
<div><p>AI can now solve many problems in mathematics, including some that had been open for decades. In this one-page report, I describe three recent breakthroughs and give five reasons to study mathematics, with examples.</p>
<div class="mats"><a class="res" href="files/why-study-mathematics.pdf">Read the page (PDF)</a></div></div>
</div>

<h2 id="houses">Houses</h2>
<p>Every student belongs to one of four houses for the whole semester. The Destiny Hat chooses the house. In the first week of classes, you put on the hat and answer a few questions, and then you hear the name of your house. The voice in the hat is that of Mímir, who guards the well of wisdom in Norse mythology. If you register later, you speak with the hat when you join.</p>
<p>The houses are called after four Norse gods, and each has an animal, two colors, a shield, and its own words. Odin has two ravens, which fly over the whole world every day and bring him news. Tyr put his hand in the mouth of the wolf Fenrir when no other god would. Loki is the father of the Midgard Serpent, which lies in the sea around the whole world. Freya has a boar, whose name means battle-swine. Below the words of each house is the Old Norse line behind them, from the poems Grímnismál, Hávamál, and Völuspá. I will also give every member the book of their house.</p>
<div class="houses">{house_cards}</div>
<p>Each house has a legend, which begins in the year 139. You can read about <a href="/teaching/math-for-ai/houses/">the four great houses</a>, or choose your house from the pictures. The legend is fiction, and the pages are marked.</p>
<h3>Study groups and buddies</h3>
<p>I would like every student in this course to have someone to study with, and someone to ask.</p>
<ul class="slots">
<li><span class="wk">Weekly</span><span class="nt"><span class="tp">House study group</span><span class="out">Your house meets for about an hour every week, at a time that you choose together. Work through the problem set, the drills, and the reading. If a question is still open at the end, send it to me, and we will discuss it at the beginning of the next class.</span></span></li>
<li><span class="wk">Pairs</span><span class="nt"><span class="tp">Buddies</span><span class="out">You have a buddy in your house. If you miss a class, your buddy gives you the notes and goes over them with you. If your buddy has difficulty with the course, please encourage them to come to my office hours, and come along if that helps.</span></span></li>
<li><span class="wk">In class</span><span class="nt"><span class="tp">Groups for the flipped classes</span><span class="out">You solve the problems in groups of three, and the groups are formed within the houses.</span></span></li>
</ul>
<p style="margin-top:12px">You may discuss the homework in your house. <mark>Each student writes and submits their own solutions.</mark></p>

<h2 id="classes">Classes</h2>
<p>The course has 29 classes. Four of them are computer labs, with one after every four regular classes. <mark>The computer labs are in Engineering Building E319</mark>, at the regular time. Lecture notes, slides, a problem set, and additional resources will be posted here for each regular class. The five homework assignments are in the list too, on the day they are assigned. The learning outcome of each class is listed under its title.</p>
<h3 id="format">In every class</h3>
<p>We begin with five minutes of questions and answers on the previous class. <mark>We end with five to ten minutes of drills</mark>, which are short exercises that you solve on paper. We check the answers together, and the drills are not graded.</p>
<h3 id="flipped">Reading before class</h3>
<p>Please do the reading listed under each class before you come. It takes about 20 minutes, and I ask a question about it near the beginning of the class.</p>
<p><mark>Classes 22, 24, and 26 are flipped classes.</mark> You study the topic on your own first, which takes two to three hours. In class, we discuss the reading and solve three problems in groups. These classes also begin with questions and end with a short drill.</p>
<ul class="slots">{fl_rows}</ul>
<h3 id="example">Case study for the course: STS‑51‑F (Space Shuttle Challenger, July 1985)</h3>
<p>On July 29, 1985, the space shuttle Challenger was launched from Florida with seven astronauts on board. Less than six minutes later, one of its three main engines was shut down. The crew still reached orbit safely. The flight is called STS‑51‑F, where STS is short for Space Transportation System. It is our case study for the whole semester.</p>
<p>We need much of the same mathematics to launch a space shuttle and to train an AI. For example, we use gradients to find the best path to orbit, and we also use them to train neural networks. In the computer labs, we build <a href="#system">an AI system</a> for a flight like this one. We improve it as we cover new mathematics, and we test every change.</p>
{class_rows}

<h2 id="mimir-cup">Mímir Cup</h2>
<div class="cuprow"><img src="files/houses/mimir-cup.png" width="640" height="640" loading="lazy" alt="The emblem of the Mímir Cup, a covered cup with four handles and the name Mímir in runes"><div>
<p>On {long_date(DAY[CUP])}, two weeks before finals week, the four houses compete for the Mímir Cup in place of a lecture. It is also a review of the course. The competition has three parts, for 100 points in total.</p>
<p>In Norse mythology, Mímir guards the well of wisdom, and Odin gives up one of his eyes for a drink from it. The runes on the cup spell Mímir.</p>
<p><a href="/teaching/math-for-ai/mimir-cup/">The page of the Mímir Cup</a> is for visitors, and for anyone who would like to know how it began.</p>
</div></div>
<ul class="slots cup">
<li><span class="wk">Before</span><span class="nt"><span class="tp">Coffee, from 8:30 am</span></span></li>
<li><span class="wk">Mímir Cup</span><span class="nt"><span class="tp">9:00 to 10:20 am, Classroom Building C304</span></span></li>
<li><span class="wk">After</span><span class="nt"><span class="tp">Pizza</span></span></li>
<li><span class="wk">Visitors</span><span class="nt"><span class="tp">Open to the public</span><span class="out">Everyone is welcome to come and watch. The number of seats is limited by the size of the room, and the students in the course are seated first.</span></span></li>
</ul>
<h3>The three parts</h3>
<ul class="slots rounds">
<li><span class="wk">40 points</span><span class="nt"><span class="tp">Problem solving, 25 minutes</span><span class="out">Ten problems from the course, similar to the drills. Some of them have a picture. You work on them together, and a different member of the house writes and explains each answer.</span></span></li>
<li><span class="wk">20 points</span><span class="nt"><span class="tp">Rapid fire, 12 minutes</span><span class="out">Short questions about the words, ideas, and results of the course, including our case study. Your house has two minutes for ten questions, and for three of them, we show a picture and ask about it. A different member answers each one, alone, and the other houses have different questions.</span></span></li>
<li><span class="wk">40 points</span><span class="nt"><span class="tp">Project presentation, 30 minutes</span><span class="out">Each house chooses the final project of one of its members and presents it in five minutes, with up to three slides, for an audience that has not taken the course. Another house then asks a question.</span></span></li>
</ul>
<p style="margin-top:12px">The project does not have to be finished on this day. We are interested in the problem, the mathematics, and your first results. Everyone in the house helps to prepare, and at least two of you speak. This presentation does not count toward the 25 points for the final presentation, but it is good practice for it. Please send me your slides by noon on Wednesday, April 28.</p>
<h3 id="bonus">Bonus points</h3>
<p>Every student in the course who takes part receives bonus points toward the course grade. You receive 1 point for taking part, and up to 4 more in proportion to the score of your house. For example, if your house scores 70 out of 100, each of you receives 1 + 4 × 0.70 = 3.8 points. <mark>The most you can receive is {BONUS_MAX} points.</mark> The winning house receives 5 only with a perfect score.</p>
<p>If I curve the grades, I do that first, and then I add the bonus points. You will find your points on Blackboard. They can raise your grade, and they do not affect the grade of anyone else.</p>
<p>The cup has a lid and four handles, one for each house, because any of the four can win it. The name Mímir is on the front, and MATHEMATICS is on the base at the back. The house with the highest score keeps the cup until the next Mímir Cup, and puts its name and the year into it on a strip of cloth. Each member of the house also receives a champion T-shirt. The words on the shirt, “Everything for <em>one</em> drink from the Well”, are about this story. The runes above them say the same in Old Norse: <em>Allt fyrir einn drykk af Brunninum</em>.</p>
<img class="tee" src="files/houses/t-shirt.png" width="1200" height="788" loading="lazy" alt="The champion T-shirt in black and deep green, with the CICI Lab logo on the right sleeve, and the cup and the words Mímir Cup Champion, Math Edition 2027, The University of Texas at El Paso, Everything for one drink from the Well, in runes and in English, on the back">

<h2 id="system">The AI system</h2>
<p>On STS-51-F, the engine was shut down 5 minutes and 43 seconds after liftoff, because two temperature sensors were reading too high. NASA's engineers later concluded that the sensors had probably failed. You can read <a href="https://ibiblio.org/apollo/Shuttle/Reports/Mission%20Reports/STS-51-F%20National%20Space%20Transportation%20System%20Mission%20Report.pdf">NASA's report on the flight</a>.</p>
<p>In the computer labs, we build an AI system for this kind of failure. We use it to decide whether the engine or the sensors have failed, and we calculate how sure we are. If we lose an engine, we use it to find a new path to orbit. We also use it to explain the decision to the crew in plain English.</p>
<h3 id="versions">Three versions in every lab</h3>
<p>In every lab, we answer the same question with three versions and compare the results.</p>
<ol class="rules">
<li><strong>Plain AI.</strong> We put all the data into one neural network, and we give it no information about the shuttle.</li>
<li><strong>A chatbot.</strong> We put the same data into a prompt for Claude, ChatGPT, or Gemini.</li>
<li><strong>AI + math.</strong> We use the mathematics from class to prepare the data and to design the network, and we calculate directly what does not have to be learned.</li>
</ol>
<p>A neural network can learn a great deal from thousands of examples. <mark>We expect mathematics to help most when we have little data, or when a failure is different from the ones we trained on.</mark> The labs are designed to test this.</p>
<h3>How we keep the comparison fair</h3>
<ol class="rules">
<li>All three versions get the same information and the same test flights.</li>
<li>We also train plain AI on more flights, to see whether it improves.</li>
<li>We ask the chatbot three times, each time in a new chat, and we record its name, the date, and all three results.</li>
<li>Before each test, we write down which number we expect to improve, and why.</li>
<li>If AI + math does better, we take the mathematics out and repeat the test, to confirm that the mathematics was the reason.</li>
</ol>
<p><mark>Credit is given for improvements that you can explain with mathematics.</mark> An honest report of a test in which plain AI or the chatbot did better earns the same credit.</p>

<h2 id="labs">Computer labs</h2>
<p>In the four computer labs, we simulate a launch and build our AI. For the launch, we use NASA's data from Discovery's flight on July 4, 2006 (STS-121), because NASA has published data for the whole climb. For the engine failure, we use Challenger's flight in 1985.</p>
<p><mark>Each lab uses your code from the previous one.</mark></p>
<div class="labs">
{lab_cards}
</div>

<h2 id="trip">Field trip</h2>
<p>After Class 20, we visit Launch Site One, Blue Origin's launch facility north of Van Horn, Texas. Blue Origin flew its New Shepard rocket from there 38 times.</p>
<ul class="slots">
<li><span class="wk">When</span><span class="nt">One weekend after Class 20</span>{soon("Date announced in class")}</li>
<li><span class="wk">Travel</span><span class="nt">Transportation, forms, and what to bring</span>{soon()}</li>
</ul>

<h2 id="homework">Homework</h2>
<p>There are five homework assignments, due on Blackboard at 11:59 pm. Solutions are posted one week after each due date. The problem set of each class is for practice and is not graded. In Homework 4, you design a hypothesis test for grading homework fairly when students have access to AI.</p>
<ul class="slots">{hw_rows}</ul>

<h2 id="midterm">Midterm</h2>
<p>There are two midterms, one week apart, with different questions. <mark>You can take both, and the higher score counts for your 40 points.</mark> Both cover Classes 1 to 16. They are open notes, on paper, without AI. Some of the problems will be similar to the homework.</p>
<p>I will return the first midterm on {long_date(MIDTERM_BACK)}, so that you can study your mistakes before the second one. The second midterm is outside our class time. If you have another class then, please tell me by {midterm_day:%B} {midterm_day.day}, and we will find another time on the same day. If you miss the first midterm, the second one counts.</p>
<ul class="slots">
<li><span class="wk">First</span><span class="nt"><span class="when">{long_date(midterm_day)}, 9:00 to 10:20 am, Classroom Building C304</span><span class="tp">First midterm</span></span>{soon("Exam and solutions posted after grading")}</li>
<li><span class="wk">Second</span><span class="nt"><span class="when">{long_date(MIDTERM2)}, {MIDTERM2_TIME}, room announced in class</span><span class="tp">Second midterm</span></span>{soon("Exam and solutions posted after grading")}</li>
</ul>

<h2 id="final">Final project</h2>
<p>In the final project, you combine the four labs into one AI system and improve one part of it with mathematics from the second half of the course. Possible topics include Fourier analysis for the motion of the propellant in the tank, symmetry for the three engines, and a small language model that explains the decision to the crew.</p>
<p>You write a paper, prepare slides, and present your work. <mark>The presentation is without AI, and it counts for 25 points.</mark> I read your paper and your code before you present, and I ask you questions about them. The paper should follow the technical writing framework that we use in the CICI (Computational Intelligence for Collective Impact) Lab.</p>
<p>In Class 29, we test your system on a kind of failure that was not in the labs. <mark>The presentations and the oral final exam are on {long_date(FINAL_DAY)}, from {FINAL_TIME}</mark>, which is the final examination time for our class.</p>
<ul class="slots">
<li><span class="wk">Brief</span><span class="nt">What to build, test, write, and turn in</span><a class="res" href="files/final-project/final-project.pdf">Project description</a></li>
<li><span class="wk">Paper</span><span class="nt">CICI Lab Technical Writing Framework</span><a class="res" href="files/final-project/cici-lab-writing-framework.pdf">Framework</a><a class="res" href="files/primers/latex-starter.zip">LaTeX starter</a></li>
<li><span class="wk">Slides</span><span class="nt">CICI Slides</span><a class="res" href="/assets/resources/cici-slides-v2.2.zip">Theme (.zip)</a><a class="res" href="/assets/resources/cici-slides-manual.pdf">Manual</a></li>
<li><span class="wk">Dates</span><span class="nt">Proposal, one paragraph, {short_date(PROPOSAL)}<br>Code, before class, {short_date(CODE)}<br>Paper and slides, {short_date(PAPER)}, at noon<br>Presentation and oral final exam, {short_date(FINAL_DAY)}</span></li>
</ul>

<h2 id="policies">Course policies</h2>
<dl class="pol">{"".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in policies)}</dl>
'''
OUT.write_text(page, encoding="utf-8")
print("wrote", OUT)
