# Builds index.html (the Mathematics for AI course page) from the text below.
# Run: python3 build.py   (from this folder). Jekyll then wraps it in the site layout.
import html, json, pathlib
from datetime import date, timedelta
from outcomes import CLASSES, LABS as LAB_OUTCOMES
e = html.escape
OUT = pathlib.Path(__file__).parent / "index.html"
EMAIL = "ssreehari@utep.edu"

outcomes = [
 "Read a mathematical expression aloud in plain English, naming each symbol and what the whole expression claims.",
 "Translate an observation into an equation, and an equation back into a prediction you can test.",
 "Work fluently in the four languages of AI: linear algebra (vectors, matrices, eigenvectors, the SVD, rank), calculus (gradients, the chain rule, differential equations, Fourier analysis), probability and information (Bayes' theorem, cross-entropy, KL divergence, the central limit theorem, confidence intervals), and logic and proof.",
 "Explain from first principles, and implement from scratch, the core of each family of AI systems: classical machine learning, deep learning, reinforcement learning, frontier and small language models, and world models.",
 "Diagnose a model that trains badly by reading its symptoms as mathematics, such as vanishing or exploding gradients, a saturated softmax, a step size past the stability limit, or an evaluation reported without error bars.",
 "Recognize the structure behind the symbols, including symmetry (equivariant networks) and shape (topological data analysis and the manifold hypothesis).",
 "Read a research paper the way a practitioner does: find the main claim, locate the argument, set details aside on purpose, and restate the result in your own words.",
 "Improve an AI using mathematics you can derive, and run a fair test to show which piece of mathematics helped.",
 "Write a short, original mathematical paper with a precise claim, defined notation, an argument, and an honest account of what you could and could not prove.",
]
books = [
 ("The Book of Mathematical Fluency", "Suhas Sreehari · draft chapters", "Our main reading. I post each chapter on Blackboard before the week it is used.", ""),
 ("Mathematics for Machine Learning", "Deisenroth, Faisal and Ong · Cambridge, 2020 · free PDF", "Linear algebra, calculus and probability as machine learning uses them.", "https://mml-book.github.io/"),
 ("Introduction to Linear Algebra, 6th edition", "Gilbert Strang · Wellesley-Cambridge, 2023", "The standard first course in linear algebra, with MIT video lectures to match.", "https://math.mit.edu/~gs/linearalgebra/"),
 ("Introduction to Probability", "Joe Blitzstein and Jessica Hwang · free online edition", "The book behind Harvard's Stat 110, with lectures and practice problems.", "https://stat110.hsites.harvard.edu/"),
 ("Convex Optimization", "Stephen Boyd and Lieven Vandenberghe · Cambridge, 2004 · free PDF", "Optimization theory and algorithms. Boyd's Stanford lectures are free online.", "https://web.stanford.edu/~boyd/cvxbook/"),
 ("Information Theory, Inference, and Learning Algorithms", "David MacKay · Cambridge, 2003 · free PDF", "Entropy, coding and Bayesian inference in one book.", "https://www.inference.org.uk/itila/book.html"),
 ("Deep Learning", "Goodfellow, Bengio and Courville · MIT Press, 2016 · free online", "Part I is a compact review of the mathematics behind deep learning.", "https://www.deeplearningbook.org/"),
 ("Deep Learning: Foundations and Concepts", "Chris Bishop and Hugh Bishop · Springer, 2024 · free to read online", "A modern textbook that includes transformers and diffusion models.", "https://www.bishopbook.com/"),
 ("Reinforcement Learning: An Introduction, 2nd edition", "Richard Sutton and Andrew Barto · MIT Press, 2018 · free PDF", "The standard text for value functions, Q-learning and policy gradients.", "http://incompleteideas.net/book/the-book-2nd.html"),
]
policies = [
 ("AI assistants", "Use them as you would a fast, well-read classmate who is sometimes wrong. Ask them to explain a symbol, check your algebra or help debug code. You are responsible for every equation and every line of code you turn in, and I may ask you to read one of your equations aloud and explain it in my office. The midterm is done without AI tools, because I want to see how well you read on your own."),
 ("Attendance", "Outdoor sessions and computer labs are class meetings. If you have to miss one, tell me at least a day ahead when you can, and I will give you the data and a short make-up task. The field trip is an extra session on a weekend and is not a class meeting."),
 ("Late work", "You have three late days to spend across the homework, in whole days, with no questions asked. After that, late homework loses 10% per day. The midterm and the final project have no late days."),
 ("Collaboration", "Talk about anything with anyone. Write your own code and your own words, and name in your write-up anyone who helped you."),
 ("Accommodations", "If you have a disability that affects your work in this course, including the outdoor parts, contact UTEP's Center for Accommodations and Support Services (CASS) and then come see me. I will have a version of every outdoor activity that works for you."),
 ("Academic integrity", "Work you submit must be your own, as described in UTEP's Handbook of Operating Procedures. I report suspected violations to the Office of Student Conduct and Conflict Resolution."),
 ("Changes", "This page and the syllabus may change during the semester. I will announce any change in class and on Blackboard at least a week before it takes effect."),
]
facts = [("Course", "ECE 4390 / 5390 / 6390 · 3 credits"), ("Term", "Spring 2027"), ("Meets", "Tuesday and Thursday, 9:00 to 10:20 am"),
         ("Room", "Classroom Building C304"), ("Computer labs", "Engineering Building E319"), ("Instructor", "Prof. Suhas Sreehari"), ("Office", "E315, Engineering Building"),
         ("Office hours", "To be announced in the first week"), ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')]
sections = [("outcomes","Learning outcomes"),("prereq","Prerequisites"),("primers","Primers"),("syllabus","Syllabus"),("books","Reference books"),
            ("classes","Classes"),("system","The AI we will build"),("labs","Computer labs"),("trip","Field trip"),("homework","Homework"),("midterm","Midterm"),("final","Final project"),("policies","Policies")]

def soon(label="Posted soon"):
    return f'<span class="soon">{label}</span>'

# ---- Calendar -------------------------------------------------------------------------------
# UTEP Spring 2027: January 19 to May 6, no classes March 15 to 19. That gives 30 Tuesday and
# Thursday meetings: 29 numbered classes and the midterm, which comes right after Class 17.
START, END = date(2027, 1, 19), date(2027, 5, 6)
BREAK = (date(2027, 3, 15), date(2027, 3, 19))
LAB_AT = {5: 1, 10: 2, 15: 3, 20: 4}      # class number: lab number
MIDTERM_AFTER, TRIP_AFTER = 17, 20

# Topics and learning outcomes are in outcomes.py. To post material for a class, add it here by class number, for example
#   1: dict(notes="files/class-01-notes.pdf", slides="...", pset="...", extra="..."),
POSTED = {
}
# The same for the labs (manual, code), the midterm (exam, key) and the field trip (details).
LAB_POSTED = {1: dict(manual="files/lab-1/lab-1-manual.pdf", code="files/lab-1/lab-1-code.zip",
                       colab="https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/lab-1/lab-1.ipynb"), 2: dict(manual="", code=""), 3: dict(manual="", code=""), 4: dict(manual="", code="")}
MIDTERM_POSTED = dict(exam="", key="")
TRIP_DETAILS = ""

MATERIALS = [("notes", "Lecture notes"), ("slides", "Slides"), ("pset", "Problem set"), ("extra", "Additional resources")]

def pill(name, link):
    return f'<a class="res" href="{e(link)}">{name}</a>' if link else f'<span class="res todo" title="Posted soon">{name}</span>'

meetings, d, week = [], START, 1
while d <= END:
    if d.weekday() == 1 and d > START and not BREAK[0] <= d <= BREAK[1]:
        week += 1
    if d.weekday() in (1, 3) and not BREAK[0] <= d <= BREAK[1]:
        meetings.append((week, d))
    d += timedelta(1)

def when(week, d):
    return f'Week {week} · {d:%a}, {d:%b} {d.day}'

def long_date(d):
    return f'{d:%A}, {d:%B} {d.day}'

def row(chip, title, when_, pills, cls="", id_="", out=""):
    return (f'<li{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><span class="wk">{chip}</span>'
            f'<span class="nt"><span class="when">{when_}</span><span class="tp">{title}</span>{f'<span class="out">{e(out)}</span>' if out else ""}</span><span class="mats">{pills}</span></li>')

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

DATA_AVA = ("Altitude, speed and acceleration of STS-121", "NASA classroom data, every 20 seconds", "https://education.ti.com/-/media/215A0BAA7A864DADA204067D85E903F5")
DATA_M = ("Mass of STS-121 in the first two minutes", "NASA classroom data, every 10 seconds", "https://education.ti.com/-/media/1BF9ACBDE60F49A9ADCFB829634B37E8")

LABS = {
 1: dict(title="The mass and speed of the shuttle", math_="Logarithms, the rocket equation, least squares, residuals",
   text=["NASA has published the mass, speed and acceleration of the shuttle during its climb. We start with the mass and fit a straight line to it. For the first two minutes, our line looks like a good fit. Then we plot the residuals and see that it is not, because the boosters burn unevenly.",
         "Then we look at the flight after the boosters have separated. We plot one over the acceleration against time, and we get a straight line. From its slope, we find the exhaust velocity of the main engines. We put that number into the rocket equation and work out how much speed the engines could have added. The shuttle gained less than that, and we work out where the rest went."],
   eq=math(f'{dv}{mo("=")}{ve}<mspace width="0.17em"/><mi>ln</mi>{big(frac(m0, m1))}'),
   key=f'The speed we gain is denoted by {inline(dv)}, and the exhaust velocity is denoted by {inline(ve)}. The masses before and after the burn are denoted by {inline(m0)} and {inline(m1)}.',
   ai="So far, we have trained the network on raw sensor readings. Now we use our line to predict the acceleration with three good engines, and we give the network the difference between our prediction and the reading. Then we take things out, one at a time, to find out why we did better.",
   start="NASA's data tables and an ordinary neural network", turn="Your notebook, with the exhaust velocity, how sure you are of it, the speed we lost, and the test results of your networks, and one page on why the results changed",
   figs=("1a", "1b"), cap="NASA's data for STS-121 (circles) and the lines we fit to them.",
   res=[DATA_AVA, DATA_M, ("Ideal rocket equation", "NASA Glenn Research Center, with the derivation", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/")]),
 2: dict(title="Simulating the ascent", math_="Vectors, rotations, differential equations, limits and convergence",
   text=["We draw the thrust, the drag and the gravity on the shuttle as vectors. We add them up and write a differential equation for the motion. Then we solve it in small time steps. I will give you the pitch schedule, which is the angle of the thrust at each moment of the flight.",
         "We start with a large time step and make it smaller until our answer stops changing. We watch how fast the error shrinks. Then we plot our altitude and speed on top of the flight data and see how close we got."],
   eq=math(f'{xb}{par(mi("t")+mo("+")+mi("h"))}{mo("≈")}{xb}{par(mi("t"))}{mo("+")}{mi("h")}{fb}{par(mi("t")+mo(",")+xb+par(mi("t")))}'),
   key=f'The position, velocity and mass at time {inline(mi("t"))} are denoted by {inline(xb)}. Their rates of change are denoted by {inline(fb)}, and the time step is denoted by {inline(mi("h"))}.',
   ai="Shuttle engines almost never failed, so we have very few real failures to learn from. With our simulator, we can make as many as we like. We make 20,000 failed flights and train the network on them.",
   start="The mass model and exhaust velocity from Lab 1", turn="Your simulator, within 5 km of the measured altitude of STS-121, a plot of your error against the time step, and the network you trained on your own flights",
   figs=("2a", "2b"), cap="Our simulated ascent (line) and the flight data (circles). We stay within 3.3 km of the measured altitude.",
   res=[DATA_AVA, ("Earth atmosphere model, metric units", "NASA Glenn Research Center, for the air density in the drag term", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/earth-atmosphere-equation-metric/"),
        ("Neural Ordinary Differential Equations", "Chen, Rubanova, Bettencourt and Duvenaud, 2018, for the same equation used as a neural network", "https://arxiv.org/abs/1806.07366")]),
 3: dict(title="Choosing the path to orbit", math_="Gradients, the chain rule, constrained optimization, Lagrange multipliers",
   text=["Now we choose the pitch schedule ourselves. We want as much mass as possible left when the engines cut off, because we can then carry more payload. We also have to finish level at 105 km, and we have to keep the dynamic pressure at or below 31 kPa.",
         "We change each pitch angle a little and work out how much the final mass changes. This is the gradient. To compute it, we apply the chain rule through every time step of our simulator. We train neural networks with the same calculation, and there we call it backpropagation."],
   eq=math(f'<munder><mi>max</mi><mi>θ</mi></munder><mspace width="0.3em"/>{mi("m")}{par(tf)}') + '<p class="st">subject to</p>'
      + '<div class="cons">' + inline(f'{mi("q")}{par(mi("t"))}{mo("≤")}{mn(31)}<mspace width="0.25em"/><mtext>kPa</mtext>')
      + inline(f'{mi("z")}{par(tf)}{mo("=")}{mn(105)}<mspace width="0.25em"/><mtext>km</mtext>')
      + inline(f'<msup>{mi("z")}<mo>′</mo></msup>{par(tf)}{mo("=")}{mn(0)}') + '</div>',
   key=f'The pitch angles are denoted by {inline(mi("θ"))}, and the time of engine cutoff is denoted by {inline(tf)}. The mass is {inline(mi("m"))}, the dynamic pressure is {inline(mi("q"))}, the altitude is {inline(mi("z"))}, and the climb rate is {inline("<msup><mi>z</mi><mo>′</mo></msup>")}.',
   ai="We shut down one engine at 343 seconds, as happened in 1985. If we keep to the old path, we no longer reach orbit. We use our optimizer to find a new path for two engines.",
   start="The simulator from Lab 2", turn="Your pitch schedule within every limit, your new path for two engines, and a paragraph on which limit costs us the most mass, based on the Lagrange multipliers",
   figs=("3a", "3b"), cap="With our first guess, we end at 182 km with 142.5 tonnes left. With the path we choose, we end at 105 km with 147.9 tonnes left.",
   res=[("An Introduction to Trajectory Optimization", "Matthew Kelly, SIAM Review, 2017, free to read", "https://epubs.siam.org/doi/10.1137/16M1062569"),
        ("Automatic differentiation in machine learning: a survey", "Baydin, Pearlmutter, Radul and Siskind", "https://arxiv.org/abs/1502.05767"),
        ("Reference Mission 3B Ascent Trajectory", "NASA planning document from 1975, with the pressure limit used for the shuttle", "https://ntrs.nasa.gov/api/citations/19760020214/downloads/19760020214.pdf")]),
 4: dict(title="Deciding under uncertainty", math_="Random variables, Bayes' theorem, confidence intervals, logistic regression, reinforcement learning",
   text=["We add random errors to the thrust, the drag and the wind, and we fly the launch 2,000 times. Then we learn to steer. We compare where we are with where we planned to be, and we correct the pitch. We use reinforcement learning to choose how strongly to correct. We report our chance of reaching orbit with a confidence interval.",
         "Next, we replace the neural network with Bayes' theorem. We start with even odds between a failing engine (E) and failed sensors (S). We update the odds after every reading and watch them move. We also decide how sure we want to be before we shut an engine down, because one mistake is worse than the other.",
         "In the last part, we go back to January 28, 1986, the day we lost Challenger and its seven astronauts. The forecast was 31°F, and NASA had never launched the shuttle below 53°F. We use the O-ring records from 23 earlier flights to estimate the risk at 31°F, and we ask how much we can honestly say from those records."],
   eq=math(f'<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")+mo("∣")+yb), mi("P")+par(mi("S")+mo("∣")+yb))}{mo("=")}<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")), mi("P")+par(mi("S")))}{mo("+")}<munder><mo movablelimits="false">∑</mo><mi>k</mi></munder><mi>ln</mi><mspace width="0.17em"/>{frac(mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("E")), mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("S")))}'),
   key=f'The readings are denoted by {inline(yb)}, and the reading at step {inline(mi("k"))} is denoted by {inline(sub(mi("y"),mi("k")))}. On the left, we have the logarithm of the odds that the engine is failing. On the right, we start with the odds we believed before the readings, and we add one term for each reading.',
   ai="With Bayes' theorem, we need no training flights, and we know how sure we are. Because we steer, we stay on the new path even when the wind or the thrust is off.",
   start="The simulator from Lab 2 and the paths from Lab 3", turn="Your complete AI with its test results, and a two-page answer to the O-ring question with a confidence interval on every probability",
   figs=("4a", "4b"), cap="Altitude in 40 of our 2,000 simulated flights. We count a flight as a success if we end nearly level, within 5 km of 105 km, with the dynamic pressure below 34 kPa.",
   res=[("Challenger O-ring data", "UCI Machine Learning Repository, 23 flights", "https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring"),
        ("Personal Observations on Reliability of Shuttle", "Richard Feynman, Appendix F of the Rogers Commission report, 1986", "https://www.nasa.gov/history/rogersrep/v2appf.htm"),
        ("Reinforcement Learning: An Introduction, chapter 13", "Sutton and Barto, on policy gradients, free PDF", "http://incompleteideas.net/book/the-book-2nd.html")]),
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
        cur.append(row('<b class="chip line">Midterm</b>', '<a href="#midterm">Midterm exam</a>', when(week, d),
                       pill("Exam", MIDTERM_POSTED["exam"]) + pill("Solutions", MIDTERM_POSTED["key"]), "special"))
        continue
    k += 1
    if k in LAB_AT:
        n = LAB_AT[k]; lab_when[n] = (k, d)
        cur.append(row(f'<b class="chip">Lab {n}</b>', f'<a href="#lab-{n}">{e(LABS[n]["title"])}</a>', f'Class {k} · {when(week, d)} · Room E319',
                       pill("Manual", LAB_POSTED[n]["manual"]) + pill("Skeleton code", LAB_POSTED[n]["code"]) + pill("Related resources", f"#lab-{n}-resources"), "special", f"class-{k}", LAB_OUTCOMES[n]))
        blocks.append(cur); cur = []
        if k == TRIP_AFTER:
            blocks.append([row('<b class="chip line">Field trip</b>', "<a href=\"#trip\">Blue Origin's Launch Site One</a>", "Extra session · a weekend after Class 20", pill("Trip details", TRIP_DETAILS), "special")])
    else:
        c = POSTED.get(k, {})
        topic, out = CLASSES[k]
        cur.append(row(f"Class {k}", e(topic), when(week, d), "".join(pill(n, c.get(f, "")) for f, n in MATERIALS), id_=f"class-{k}", out=out))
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
<p class="lab-when"><b class="chip">Lab {n}</b> Class {k} · {long_date(d)} · Room E319</p>
<h3>{e(L["title"])}</h3>
{paras}
<div class="eq">{L["eq"]}<p>{L["key"]}</p></div>
<dl class="lab-facts"><div><dt>Outcome</dt><dd>{e(LAB_OUTCOMES[n])}</dd></div><div><dt>Mathematics</dt><dd>{e(L["math_"])}</dd></div><div><dt>Our AI</dt><dd>{e(L["ai"])}</dd></div><div><dt>Starts from</dt><dd>{e(L["start"])}</dd></div><div><dt>You turn in</dt><dd>{e(L["turn"])}</dd></div></dl>
<div class="mats">{pill("Manual", LAB_POSTED[n]["manual"])}{pill("Skeleton code", LAB_POSTED[n]["code"])}{pill("Open in Colab", LAB_POSTED[n]["colab"]) if LAB_POSTED[n].get("colab") else ""}</div>
</div>
<div class="lab-side">
<figure>{FIG[L["figs"][0]]}{FIG[L["figs"][1]]}<figcaption>{e(L["cap"])}</figcaption></figure>
<div class="lab-res" id="lab-{n}-resources"><h4>Related resources</h4><ul>{res}</ul></div>
</div>
</article>"""

lab_cards = "\n".join(lab_card(n) for n in LABS)

# Trial run on the same 2,000 simulated flights: percent of right diagnoses, percent that reach orbit
TRIAL = [("Trusting the sensors", "As in 1985", 49, 1), ("An ordinary neural network", "Where we all start", 50, 7),
         ("After Lab 1", "With the rocket equation and least squares", 89, 17), ("After Lab 2", "With differential equations", 94, 19),
         ("After Lab 3", "With gradients and constraints", 94, 22), ("After Lab 4", "With Bayes' theorem and steering", 94, 91)]
bar = lambda v, c: f'<span class="bar {c}"><i style="width:calc((100% - 52px)*{v/100})"></i><b>{v}%</b></span>'
trial_rows = "".join(f'<div class="tr"><span class="tl"><strong>{e(a)}</strong>{f"<small>{e(b)}</small>" if b else ""}</span>{bar(x, "dx")}{bar(y, "ob")}</div>' for a, b, x, y in TRIAL)
hw_rows = "".join(f'<li><span class="wk">HW {k}</span><span class="nt">Homework {k}</span>{soon("Assignment soon")}{soon("Solutions after the due date")}</li>' for k in range(1, 6))

page = f'''---
layout: default
title: Mathematics for Artificial Intelligence
description: Mathematics for Artificial Intelligence (ECE 4390/5390/6390), Spring 2027, The University of Texas at El Paso. Prof. Suhas Sreehari.
permalink: /teaching/math-for-ai/
kicker: '<a href="/teaching/">Teaching</a> · ECE 4390 / 5390 / 6390 · Spring 2027'
heading: "Mathematics for Artificial Intelligence"
lead: "In this course, you will learn to read and write the mathematics that AI is built from, across classical machine learning, deep learning, reinforcement learning, world models and language models. By the end, you should be able to open a paper, look at an equation and read it as a sentence, and to take something you observed with your own eyes and write it as an equation a computer can learn from."
---
<style>
main .facts{{margin-top:0;display:flex;flex-wrap:wrap;gap:1px;background:var(--border-color);border:1px solid var(--border-color);border-radius:12px;overflow:hidden;margin:26px 0 22px}}
main .facts div{{flex:1 1 190px;background:var(--panel2);padding:12px 14px}}
main .facts dt{{font-size:.8em;color:var(--text-light)}}
main .facts dd{{margin:0;font-weight:500;color:var(--primary-color)}}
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
main .classes .when{{font-size:.8em;font-weight:400;color:var(--text-light)}}
main .classes .tp{{font-weight:600}}
main .classes .out{{font-size:.88em;font-weight:400;line-height:1.5;color:var(--text-color);margin-top:2px;max-width:62ch}}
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
main .trial{{margin:20px 0 26px;padding:18px 22px 14px;border:1px solid var(--border-color);border-radius:14px;background:var(--bg-light)}}
main .tr{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:center;padding:9px 0;border-top:1px solid var(--border-color)}}
main .tr.th{{border-top:0;padding-top:0;font-size:.86em;font-weight:600;color:var(--text-light)}}
main .tl strong{{display:block;font-weight:600}} main .tl small{{display:block;font-size:.84em;color:var(--text-light)}}
main .bar{{display:flex;align-items:center;gap:9px}} main .bar i{{display:block;height:16px;border-radius:3px;min-width:3px;flex:none}} main .bar b{{font-size:.9em;font-weight:600;font-variant-numeric:tabular-nums}}
main .bar.ob i{{background:var(--accent-color)}} main .bar.dx i{{background:#D7E6F7;box-shadow:inset 0 0 0 1px #0D5EAF}}
main .trial p{{margin:12px 0 0;max-width:none;font-size:.86em;line-height:1.55;color:var(--text-light)}}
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
@media (max-width:760px){{main .trial{{padding:16px 14px 12px}} main .tr{{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4px 14px}} main .tr .tl{{grid-column:1/-1}} main ul.slots.classes li{{flex-wrap:wrap}} main .classes .wk{{flex-basis:100%}} main .classes .nt{{flex-basis:100%}} main .classes .mats{{justify-content:flex-start;flex-basis:100%}} main .lab-facts div{{grid-template-columns:minmax(0,1fr);gap:0}} main .eq math[display=block]{{font-size:1.08em}} main #lab-4 .eq{{padding-left:10px;padding-right:10px}} main #lab-4 .eq math[display=block]{{font-size:.9em}}}}
@media print{{main .lab{{break-inside:avoid}}}}
main .wk{{font:700 .85em Montserrat,sans-serif;color:var(--link-color);min-width:60px}}
main .nt{{flex:1 1 150px;color:var(--primary-color)}}
main .soon{{font-size:.8em;color:var(--text-light);border:1px solid var(--border-color);border-radius:999px;padding:2px 10px}}
main dl.pol{{display:grid;gap:10px;margin:0}}
main dl.pol div{{background:var(--bg-light);border:1px solid var(--border-color);border-radius:10px;padding:14px 18px}}
main dl.pol dt{{font:700 1em Montserrat,sans-serif;color:var(--primary-color);margin-bottom:3px}}
main dl.pol dd{{margin:0}}
</style>

<dl class="facts">{"".join(f'<div><dt>{e(k)}</dt><dd>{v if "<a " in v else e(v)}</dd></div>' for k, v in facts)}</dl>

<nav class="jump" aria-label="Course sections">{"".join(f'<a href="#{i}">{e(n)}</a>' for i, n in sections)}</nav>

<h2 id="outcomes">Learning outcomes</h2>
<p>When you finish this course, you will be able to:</p>
<ol class="outcomes">{"".join(f"<li>{e(o)}</li>" for o in outcomes)}</ol>

<h2 id="prereq">Prerequisites</h2>
<div class="two">
<div class="card"><h3>What you need</h3><p>Calculus II and one programming course in any language. Linear algebra helps, but we build it from the beginning. You will also need a laptop that runs Python 3 with NumPy, Matplotlib, Seaborn and PyTorch. Google Colab works if your laptop is old or has no GPU.</p></div>
<div class="card"><h3>Who the course is for</h3><p>ECE 4390 is for upper-level undergraduates, and ECE 5390 and 6390 are for graduate students. The course counts toward your degree as an ECE elective. Students from computer science and the physical sciences are welcome.</p></div>
</div>

<h2 id="primers">Primers</h2>
<p>If you have never used Python or LaTeX, start here. I wrote both primers for beginners. Each one ends with practice problems, answers, and two pages of cheat sheets that you can print.</p>
<div class="two">
<div class="card"><h3>Python for beginners</h3><p>We start with a first line of code and work up to matrices, data files and plots with Seaborn. We use everyday examples, and I list the common pitfalls. There are ten bugs to find, and a section on writing code that other people can read. You will need this for the computer labs.</p><div class="mats"><a class="res" href="files/primers/python-primer.pdf">Primer</a><a class="res" href="files/primers/python-primer.pdf#page=39">Cheat sheet</a><a class="res" href="files/primers/python-primer.ipynb" download>Practice notebook</a><a class="res" href="https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/primers/python-primer.ipynb">Open in Colab</a></div></div>
<div class="card"><h3>LaTeX for beginners</h3><p>We write reports with equations, tables, figures and references, and we make slides with the theme from my lab. You can use the starter files for your homework.</p><div class="mats"><a class="res" href="files/primers/latex-primer.pdf">Primer</a><a class="res" href="files/primers/latex-primer.pdf#page=24">Cheat sheet</a><a class="res" href="files/primers/latex-starter.zip">Starter files</a><a class="res" href="/assets/resources/cici-slides-manual.pdf">Slides manual</a></div></div>
</div>

<h2 id="syllabus">Syllabus</h2>
<div class="empty">The week-by-week syllabus will be posted here before the first class.</div>

<h2 id="books">Reference books</h2>
<p><mark>You do not need to buy a textbook.</mark> We read draft chapters of my book. The other books are for reference, and you can read all of them except Strang's free online.</p>
<div class="books">{"".join(f'<div class="card{" main" if i == 0 else ""}">' + (f'<a class="t" href="{u}">{e(t)}</a>' if u else f'<span class="t">{e(t)}</span>') + f'<span class="m">{e(m)}</span><span>{e(d)}</span></div>' for i, (t, m, d, u) in enumerate(books))}</div>

<h2 id="classes">Classes</h2>
<p>We meet for 29 classes. Four of them are computer labs, and we do one after every four regular classes. <mark>For the computer labs, we meet in Room E319 of the Engineering Building</mark>, at our regular time. For each regular class, I will post lecture notes you can print, slides, a problem set and additional resources here. Under each title, you can read what you will be able to do after that class.</p>
{class_rows}

<h2 id="system">The AI we will build</h2>
<p>On July 29, 1985, seven astronauts lost an engine on the way to orbit. They were on Challenger, on flight STS-51-F, and we can still read <a href="https://ibiblio.org/apollo/Shuttle/Reports/Mission%20Reports/STS-51-F%20National%20Space%20Transportation%20System%20Mission%20Report.pdf">the mission report</a>. The engine was shut down 5 minutes and 43 seconds after liftoff, because two temperature sensors were reading too high. NASA's engineers later concluded that the sensors had probably failed. The astronauts reached orbit on the two engines they had left.</p>
<p>In this course, we will build an AI for that moment. With it, we will tell a failing engine from a failed sensor, and we will know how sure we are. We will find a new path to orbit, and we will explain our decision to the crew in plain English.</p>
<p>We all start with the same ordinary neural network, trained on 1,000 simulated flights. In each lab, we add some of the mathematics we have learned. Then we fly the same 2,000 test flights again and watch how our numbers change.</p>
<div class="trial">
<div class="tr th"><span class="tl">2,000 test flights</span><span>Diagnosed correctly</span><span>Reached orbit</span></div>
{trial_rows}
<p>These numbers are from a trial run of the labs, in simulation. On every test flight, either an engine is failing or its sensors have failed. For the last column, we count only the flights that could still reach orbit. Even with a perfect diagnosis, we would reach orbit on 94% of them. We do not steer until Lab 4, so we miss orbit on most of the earlier flights. In 1985, the shuttle was steered all the way.</p>
</div>
<h3>How we check that the mathematics helped</h3>
<p>We do the same four things for every change.</p>
<ol class="rules">
<li>We work out the change on paper and write down which number we expect to improve.</li>
<li>We fly the 2,000 test flights before and after the change.</li>
<li>We take the change out and fly them once more, so that we can be sure of the reason.</li>
<li>We write down, in plain English, why it helped or why it did not.</li>
</ol>
<p><mark>You get credit for improvements you can derive.</mark> We could also get better numbers with a bigger network or more data. In the trial run, we had to train the ordinary network on 20,000 flights to do about as well as we did with 1,000 flights and the line from Lab 1.</p>
<p>In Lab 1, we also find a second way to do better. The temperatures climb whether the engine or the sensors have failed, so we cannot use them to decide, and we can leave them out. With 1,000 training flights, this helps us about as much as our line. With only 50 flights, we get 53% right without the line and 79% with it.</p>

<h2 id="labs">Computer labs</h2>
<p>Over four computer labs, we build the launch and the AI together. For the launch, we use NASA's data from Discovery's flight on July 4, 2006 (STS-121), because NASA has published the whole climb. For the engine failure, we go back to Challenger's flight in 1985.</p>
<p><mark>You will need your code from each lab in the next one</mark>, so keep your files.</p>
<div class="labs">
{lab_cards}
</div>

<h2 id="trip">Field trip</h2>
<p>After Class 20, we visit Launch Site One, Blue Origin's launch facility north of Van Horn, Texas. Blue Origin flew its New Shepard rocket from there 38 times. We will have finished all four labs by then.</p>
<ul class="slots">
<li><span class="wk">When</span><span class="nt">A weekend after Class 20, in addition to our 29 classes</span>{soon("Date announced in class")}</li>
<li><span class="wk">Travel</span><span class="nt">Transportation, forms, and what to bring</span>{soon()}</li>
</ul>

<h2 id="homework">Homework</h2>
<p>There are five homework assignments. Solutions go up after each due date.</p>
<ul class="slots">{hw_rows}</ul>

<h2 id="midterm">Midterm</h2>
<p>The midterm is on {long_date(midterm_day)}, in our regular room and at our regular time, right after Class 17. It is open notes. Bring your notes printed on paper.</p>
<ul class="slots">
<li><span class="wk">Exam</span><span class="nt">Midterm exam</span>{soon("Posted after the exam")}</li>
<li><span class="wk">Key</span><span class="nt">Midterm solutions</span>{soon("Posted after grading")}</li>
</ul>

<h2 id="final">Final project</h2>
<p>For the final project, you make your AI better one more time, and you choose how. You could use Fourier analysis to take the slow sway of the propellant out of the readings. You could use the fact that the three engines are alike, so that you need fewer training flights. You could also train a small language model to explain the decision to the crew.</p>
<p>In our last class, I will give you a failure you have never seen, and we will watch how your AI does. After that, you have an oral final exam, where you also present your project.</p>
<ul class="slots">
<li><span class="wk">Brief</span><span class="nt">Project description and topics</span>{soon()}</li>
<li><span class="wk">Dates</span><span class="nt">Proposal, presentation and report deadlines</span>{soon()}</li>
<li><span class="wk">Oral</span><span class="nt">Oral final exam and presentation schedule</span>{soon()}</li>
</ul>

<h2 id="policies">Course policies</h2>
<dl class="pol">{"".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in policies)}</dl>
'''
OUT.write_text(page)
print("wrote", OUT)
