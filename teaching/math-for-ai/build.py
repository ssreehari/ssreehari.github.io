# Builds index.html (the Mathematics for AI course page) from the text below.
# Run: python3 build.py   (from this folder). Jekyll then wraps it in the site layout.
import html, json, pathlib
from datetime import date, timedelta
from outcomes import CLASSES, LABS as LAB_OUTCOMES
e = html.escape
OUT = pathlib.Path(__file__).parent / "index.html"
EMAIL = "ssreehari@utep.edu"

outcomes = [
 "Read a mathematical expression and explain it in plain English.",
 "Write an equation for something you have observed, and use it to make a prediction that you can test.",
 "Work comfortably with linear algebra, calculus, probability, information theory, logic and proof. The topics are listed under Classes.",
 "Explain how the main kinds of AI work, and program simple versions of them yourself. We cover classical machine learning, deep learning, reinforcement learning, language models and world models.",
 "Work out why a model is training badly. For example, the gradients may be vanishing, or the step size may be too large.",
 "Use symmetry and topology to understand data and to design better networks.",
 "Read a research paper, find its main result, and explain it in your own words.",
 "Use mathematics to improve an AI, and run a fair test to check that it helped.",
 "Write a short mathematical paper of your own, and be honest about what you could not prove.",
]
books = [
 ("The Book of Mathematical Fluency", "Suhas Sreehari · draft chapters", "Our main reading. I post each chapter on Blackboard before the week it is used.", ""),
 ("Mathematics for Machine Learning", "Deisenroth, Faisal and Ong · Cambridge, 2020 · free PDF", "The linear algebra, calculus and probability we need for machine learning.", "https://mml-book.github.io/"),
 ("Introduction to Linear Algebra, 6th edition", "Gilbert Strang · Wellesley-Cambridge, 2023", "The standard first course in linear algebra, with MIT video lectures to match.", "https://math.mit.edu/~gs/linearalgebra/"),
 ("Introduction to Probability", "Joe Blitzstein and Jessica Hwang · free online edition", "The textbook for Harvard's Stat 110. The lectures and practice problems are also online.", "https://stat110.hsites.harvard.edu/"),
 ("Convex Optimization", "Stephen Boyd and Lieven Vandenberghe · Cambridge, 2004 · free PDF", "Optimization theory and algorithms. Boyd's Stanford lectures are free online.", "https://web.stanford.edu/~boyd/cvxbook/"),
 ("Information Theory, Inference, and Learning Algorithms", "David MacKay · Cambridge, 2003 · free PDF", "Entropy, coding and Bayesian inference in one book.", "https://www.inference.org.uk/itila/book.html"),
 ("Deep Learning", "Goodfellow, Bengio and Courville · MIT Press, 2016 · free online", "Part I is a short review of the mathematics we use in deep learning.", "https://www.deeplearningbook.org/"),
 ("Deep Learning: Foundations and Concepts", "Chris Bishop and Hugh Bishop · Springer, 2024 · free to read online", "A modern textbook that includes transformers and diffusion models.", "https://www.bishopbook.com/"),
 ("Reinforcement Learning: An Introduction, 2nd edition", "Richard Sutton and Andrew Barto · MIT Press, 2018 · free PDF", "The standard text for value functions, Q-learning and policy gradients.", "http://incompleteideas.net/book/the-book-2nd.html"),
]
policies = [
 ("AI assistants", "You may ask an AI assistant to explain a symbol, check your algebra or help you debug your code. They are sometimes wrong, so please check what they tell you. You are responsible for every equation and every line of code you turn in, and I may ask you to come to my office and explain them. You may not use AI tools in the midterm, because I want to see what you can do on your own."),
 ("Homework and AI", "You do the midterm and the final presentation without AI, so they show me what you can do yourself. I will compare your homework with them. If your homework is much better than your work without AI, I will talk with you first, because there can be other reasons. If AI did most of the homework, I will lower your homework grade to match what you can do without it."),
 ("Attendance", "Outdoor sessions and computer labs are class meetings. If you have to miss one, please tell me a day ahead if you can. I will give you the data and a short make-up assignment. The field trip is an extra session on a weekend and is not a class meeting."),
 ("Late work", "You have three late days for the whole semester, and you can use them on any homework without giving a reason. After that, you lose 10% for each day your homework is late. You cannot use late days on the midterm or the final project."),
 ("Collaboration", "You may discuss the homework and the labs with anyone. Please write your own code and your own report, and tell me in the report who helped you."),
 ("Accommodations", "If you have a disability that affects your work in this course, including the outdoor parts, contact UTEP's Center for Accommodations and Support Services (CASS) and then come see me. I will have a version of every outdoor activity that works for you."),
 ("Academic integrity", "Work you submit must be your own, as described in UTEP's Handbook of Operating Procedures. I report suspected violations to the Office of Student Conduct and Conflict Resolution."),
 ("Changes", "This page and the syllabus may change during the semester. I will announce any change in class and on Blackboard at least a week before it takes effect."),
]
facts = [("Course", "ECE 4390 / 5390 / 6390 · 3 credits"), ("Term", "Spring 2027"), ("Meets", "Tuesday and Thursday, 9:00 to 10:20 am"),
         ("Room", "Classroom Building C304"), ("Computer labs", "Engineering Building E319"), ("Instructor", "Prof. Suhas Sreehari"), ("Office", "E315, Engineering Building"),
         ("Office hours", "To be announced in the first week"), ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')]
sections = [("outcomes","Learning outcomes"),("prereq","Prerequisites"),("primers","Primers"),("syllabus","Syllabus"),("books","Reference books"),
            ("why","Why study mathematics"),("classes","Classes"),("system","The AI we will build"),("labs","Computer labs"),("trip","Field trip"),("homework","Homework"),("midterm","Midterm"),("final","Final project"),("policies","Policies")]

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

# Related reading, shown under a class.
READING = {
    17: [("Challenger O-ring data", "https://archive.ics.uci.edu/dataset/92/challenger+usa+space+shuttle+o+ring", "23 flights, for logistic regression")],
    18: [("Personal Observations on the Reliability of the Shuttle", "https://www.nasa.gov/history/rogersrep/v2appf.htm", "Richard Feynman, 1986. NASA’s managers put the chance of losing a shuttle near 1 in 100,000, and working engineers put it near 1 in 100."),
         ("Report on the Challenger accident", "https://www.nasa.gov/history/rogersrep/genindex.htm", "the Rogers Commission, 1986")],
}

def row(chip, title, when_, pills, cls="", id_="", out="", reading=()):
    return (f'<li{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><span class="wk">{chip}</span>'
            f'<span class="nt"><span class="when">{when_}</span><span class="tp">{title}</span>{f'<span class="out">{e(out)}</span>' if out else ""}{"".join(f'<span class="out read">Reading: <a href="{u}">{e(t)}</a> ({e(m)})</span>' for t, u, m in reading)}</span><span class="mats">{pills}</span></li>')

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
         "Then we look at the flight after the boosters have separated. We plot one over the acceleration against time, and we get a straight line. We use its slope to find the exhaust velocity of the main engines. We put that number into the rocket equation and work out how much speed the engines could have added. The shuttle gained less than that, and we work out where the rest went."],
   eq=math(f'{dv}{mo("=")}{ve}<mspace width="0.17em"/><mi>ln</mi>{big(frac(m0, m1))}'),
   key=f'The speed we gain is denoted by {inline(dv)}, and the exhaust velocity is denoted by {inline(ve)}. The masses before and after the burn are denoted by {inline(m0)} and {inline(m1)}.',
   q='Is the engine failing, or only its sensors?', plain='We put every temperature and acceleration reading into one neural network, and we tell it nothing about the shuttle.',
   bot='We give it 20 flights with the right answers, and we ask about 40 others.',
   ours='We give the network one thing, the difference between the acceleration we read and the one we expect from our line. Then we take things out, one at a time, to find out why we did better.',
   start="NASA's data tables and a simple neural network", turn="Your notebook, with the exhaust velocity, how sure you are of it, the speed we lost, and the test results of your networks, and one page on why the results changed",
   figs=("1a", "1b"), cap="NASA's data for STS-121 (circles) and the lines we fit to them.",
   res=[DATA_AVA, DATA_M, ("Ideal rocket equation", "NASA Glenn Research Center. You will find the derivation here.", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/")]),
 2: dict(title="Simulating the ascent", math_="Vectors, rotations, differential equations, limits and convergence",
   text=["We draw the thrust, the drag and the gravity on the shuttle as vectors. We add them up and write a differential equation for the motion. Then we solve it in small time steps. I will give you the pitch schedule, which is the angle of the thrust at each moment of the flight.",
         "We start with a large time step and make it smaller until our answer stops changing. Then we plot our altitude and speed on top of the flight data and see how close we got."],
   eq=math(f'{xb}{par(mi("t")+mo("+")+mi("h"))}{mo("≈")}{xb}{par(mi("t"))}{mo("+")}{mi("h")}{fb}{par(mi("t")+mo(",")+xb+par(mi("t")))}'),
   key=f'The position, velocity and mass at time {inline(mi("t"))} are denoted by {inline(xb)}. Their rates of change are denoted by {inline(fb)}, and the time step is denoted by {inline(mi("h"))}.',
   q='An engine stops during the climb. Where will the shuttle be at 500 seconds?', plain='We train one neural network on simulated flights. It gets the pitch angles, the time of the failure, the thrust and the wind, and it predicts the altitude and the speed.',
   bot='We give it the pitch angles and the time of the failure for ten flights, and we ask for the altitude and the speed.',
   ours='We solve our differential equation. We need no training flights. We can also use the simulator to make 20,000 failed flights, and train the network from Lab 1 on them.',
   start="The mass model and exhaust velocity from Lab 1", turn="Your simulator, within 5 km of the measured altitude of STS-121, a plot of your error against the time step, and the network you trained on your own flights",
   figs=("2a", "2b"), cap="Our simulated ascent (line) and the flight data (circles). We stay within 3.3 km of the measured altitude.",
   res=[DATA_AVA, ("Earth atmosphere model, metric units", "NASA Glenn Research Center. We take the air density from here.", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/earth-atmosphere-equation-metric/"),
        ("Neural Ordinary Differential Equations", "Chen, Rubanova, Bettencourt and Duvenaud, 2018. They use the same equation as a neural network.", "https://arxiv.org/abs/1806.07366")]),
 3: dict(title="Choosing the path to orbit", math_="Gradients, the chain rule, constrained optimization, Lagrange multipliers",
   text=["Now we choose the pitch schedule ourselves. We want as much mass as possible left when the engines cut off, because we can then carry more payload. We also have to finish level at 105 km, and we have to keep the dynamic pressure at or below 31 kPa.",
         "We change each pitch angle a little and work out how much the final mass changes. This is the gradient. To compute it, we apply the chain rule through every time step of our simulator. We train neural networks with the same calculation, and there we call it backpropagation."],
   eq=math(f'<munder><mi>max</mi><mi>θ</mi></munder><mspace width="0.3em"/>{mi("m")}{par(tf)}') + '<p class="st">subject to</p>'
      + '<div class="cons">' + inline(f'{mi("q")}{par(mi("t"))}{mo("≤")}{mn(31)}<mspace width="0.25em"/><mtext>kPa</mtext>')
      + inline(f'{mi("z")}{par(tf)}{mo("=")}{mn(105)}<mspace width="0.25em"/><mtext>km</mtext>')
      + inline(f'<msup>{mi("z")}<mo>′</mo></msup>{par(tf)}{mo("=")}{mn(0)}') + '</div>',
   key=f'The pitch angles are denoted by {inline(mi("θ"))}, and the time of engine cutoff is denoted by {inline(tf)}. The mass is {inline(mi("m"))}, the dynamic pressure is {inline(mi("q"))}, the altitude is {inline(mi("z"))}, and the climb rate is {inline("<msup><mi>z</mi><mo>′</mo></msup>")}.',
   q='Which pitch angles bring us to orbit with the most mass left, within every limit?', plain='We train one neural network on flights with random pitch angles. Then we search for the angles that the network likes best.',
   bot='We explain the limits and ask for a list of 15 pitch angles.',
   ours='We follow the gradient, and we use Lagrange multipliers to keep to the limits. Then we shut down one engine and find a new path for two.',
   start="The simulator from Lab 2", turn="Your pitch schedule within every limit, your new path for two engines, and a paragraph on which limit costs us the most mass, based on the Lagrange multipliers",
   figs=("3a", "3b"), cap="With our first guess, we end at 182 km with 142.5 tonnes left. With the path we choose, we end at 105 km with 147.9 tonnes left.",
   res=[("An Introduction to Trajectory Optimization", "Matthew Kelly, SIAM Review, 2017, free to read", "https://epubs.siam.org/doi/10.1137/16M1062569"),
        ("Automatic differentiation in machine learning: a survey", "Baydin, Pearlmutter, Radul and Siskind", "https://arxiv.org/abs/1502.05767"),
        ("Reference Mission 3B Ascent Trajectory", "A NASA planning document from 1975. We take the pressure limit from here.", "https://ntrs.nasa.gov/api/citations/19760020214/downloads/19760020214.pdf")]),
 4: dict(title="Deciding under uncertainty", math_="Random variables, Bayes' theorem, confidence intervals, logistic regression, reinforcement learning",
   text=["We add random errors to the thrust, the drag and the wind, and we fly the launch 2,000 times. Then we learn to steer. We compare where we are with where we planned to be, and we correct the pitch. We use reinforcement learning to choose how strongly to correct. We report our chance of reaching orbit with a confidence interval.",
         "Next, we replace the neural network with Bayes' theorem. We start with even odds between a failing engine (E) and failed sensors (S). We update the odds after every reading. We also decide how sure we want to be before we shut an engine down, because it is worse to keep a failing engine than to shut down a good one.",
         "In the last part, we go back to January 28, 1986, the day we lost Challenger and its seven astronauts. The forecast was 31°F, and NASA had never launched the shuttle below 53°F. We use the O-ring records from 23 earlier flights to estimate the risk at 31°F, and we discuss how far we can trust our estimate."],
   eq=math(f'<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")+mo("∣")+yb), mi("P")+par(mi("S")+mo("∣")+yb))}{mo("=")}<mi>ln</mi><mspace width="0.17em"/>{frac(mi("P")+par(mi("E")), mi("P")+par(mi("S")))}{mo("+")}<munder><mo movablelimits="false">∑</mo><mi>k</mi></munder><mi>ln</mi><mspace width="0.17em"/>{frac(mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("E")), mi("p")+par(sub(mi("y"),mi("k"))+mo("∣")+mi("S")))}'),
   key=f'The readings are denoted by {inline(yb)}, and the reading at step {inline(mi("k"))} is denoted by {inline(sub(mi("y"),mi("k")))}. On the left, we have the logarithm of the odds that the engine is failing. On the right, we start with the odds we believed before the readings, and we add one term for each reading.',
   q='One engine has stopped, and the wind and the thrust are off. Can we still reach orbit?', plain='We train one neural network with reinforcement learning. It gets every reading and sets the pitch angle itself.',
   bot='We ask how likely it is that the engine is failing, and we check how often it is right when it says it is 90% sure. We also ask for a pitch angle for every 30 seconds of the climb.',
   ours="We use Bayes' theorem for the engine, so we know how sure we are. To steer, we compare our altitude and climb rate with the path from Lab 3, and we learn only two numbers, which are how strongly we correct each one.",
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
        cur.append(row(f"Class {k}", e(topic), when(week, d), "".join(pill(n, c.get(f, "")) for f, n in MATERIALS), id_=f"class-{k}", out=out, reading=READING.get(k, ())))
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
<dl class="lab-facts"><div><dt>Outcome</dt><dd>{e(LAB_OUTCOMES[n])}</dd></div><div><dt>Mathematics</dt><dd>{e(L["math_"])}</dd></div><div><dt>Question</dt><dd>{e(L["q"])}</dd></div><div><dt>Plain AI</dt><dd>{e(L["plain"])}</dd></div><div><dt>A chatbot</dt><dd>{e(L["bot"])}</dd></div><div><dt>Our version</dt><dd>{e(L["ours"])}</dd></div><div><dt>Starts from</dt><dd>{e(L["start"])}</dd></div><div><dt>You turn in</dt><dd>{e(L["turn"])}</dd></div></dl>
<div class="mats">{pill("Manual", LAB_POSTED[n]["manual"])}{pill("Skeleton code", LAB_POSTED[n]["code"])}{pill("Open in Colab", LAB_POSTED[n]["colab"]) if LAB_POSTED[n].get("colab") else ""}</div>
</div>
<div class="lab-side">
<figure>{FIG[L["figs"][0]]}{FIG[L["figs"][1]]}<figcaption>{e(L["cap"])}</figcaption></figure>
<div class="lab-res" id="lab-{n}-resources"><h4>Related resources</h4><ul>{res}</ul></div>
</div>
</article>"""

lab_cards = "\n".join(lab_card(n) for n in LABS)

# My trial runs. Lab, what we measure, then (condition, plain AI, our version).
COMPARE = [
    ("Lab 1", "Correct diagnoses on 2,000 test flights", [("50 training flights", "50%", "79%"), ("1,000 training flights", "52%", "92%")]),
    ("Lab 2", "Typical error in the altitude at 500 seconds", [("Failures at times we trained on", "0.9 km", "1.1 km"), ("Failures at later times", "3.6 km", "1.6 km")]),
    ("Lab 3", "Distance from the altitude we want, 105 km", [("250 simulated flights", "0.3 to 16 km", "0 km"), ("10,000 simulated flights", "1.2 to 3.6 km", "not needed")]),
    ("Lab 4", "Flights that reach orbit on two engines", [("1,000 training flights", "0%", "92%"), ("100,000 training flights", "95%", "not needed"), ("The engine stops 30 seconds earlier than in training", "47% to 57%", "93%")]),
]
compare_rows = "".join(f'<tbody><tr class="g"><th colspan="3"><b>{e(l)}</b> {e(w)}</th></tr>' + "".join(f"<tr><td>{e(c)}</td><td>{e(p)}</td><td><strong>{e(o)}</strong></td></tr>" for c, p, o in rows) + "</tbody>" for l, w, rows in COMPARE)
HW = {4: ("Hypothesis testing", "files/homework/homework-4.pdf", "files/homework/class.csv")}
hw_rows = "".join((f'<li><span class="wk">HW {k}</span><span class="nt">{HW[k][0]}</span><a class="res" href="{HW[k][1]}">Assignment</a><a class="res" href="{HW[k][2]}">Data (.csv)</a>{soon("Solutions after the due date")}</li>'
    if k in HW else f'<li><span class="wk">HW {k}</span><span class="nt">Homework {k}</span>{soon("Assignment soon")}{soon("Solutions after the due date")}</li>') for k in range(1, 6))

page = f'''---
layout: default
title: Mathematics for Artificial Intelligence
description: Mathematics for Artificial Intelligence (ECE 4390/5390/6390), Spring 2027, The University of Texas at El Paso. Prof. Suhas Sreehari.
permalink: /teaching/math-for-ai/
kicker: '<a href="/teaching/">Teaching</a> · ECE 4390 / 5390 / 6390 · Spring 2027'
heading: "Mathematics for Artificial Intelligence"
lead: "In this course, you will learn the mathematics behind AI. We will cover classical machine learning, deep learning, reinforcement learning, language models and world models. By the end, I want you to be able to open a research paper and understand its equations, and to write equations of your own for things you see around you."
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
main .trial{{margin:20px 0 26px;padding:18px 22px 14px;border:1px solid var(--border-color);border-radius:14px;background:var(--bg-light)}}
main .tr{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:center;padding:9px 0;border-top:1px solid var(--border-color)}}
main .tr.th{{border-top:0;padding-top:0;font-size:.86em;font-weight:600;color:var(--text-light)}}
main .tl strong{{display:block;font-weight:600}} main .tl small{{display:block;font-size:.84em;color:var(--text-light)}}
main .bar{{display:flex;align-items:center;gap:9px}} main .bar i{{display:block;height:16px;border-radius:3px;min-width:3px;flex:none}} main .bar b{{font-size:.9em;font-weight:600;font-variant-numeric:tabular-nums}}
main .bar.ob i{{background:var(--accent-color)}} main .bar.dx i{{background:#D7E6F7;box-shadow:inset 0 0 0 1px #0D5EAF}}
main .trial p{{margin:12px 0 0;max-width:none;font-size:.86em;line-height:1.55;color:var(--text-light)}}
main .cmp{{width:100%;max-width:none;border-collapse:collapse;font-size:.95em}} main .cmp th,main .cmp td{{text-align:left;padding:8px 10px 8px 0;border:0;border-top:1px solid var(--border-color);vertical-align:top;background:none}} main .cmp thead th{{border-top:0;font-size:.88em;color:var(--text-light);font-weight:600}} main .cmp .g th{{font-weight:500;padding-top:14px;color:var(--primary-color)}} main .cmp .g b{{color:var(--link-color);margin-right:6px}} main .cmp tbody tr:not(.g) td:first-child{{padding-left:14px}} main .cmp td+td,main .cmp thead th+th{{width:24%}}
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
<div class="card"><h3>LaTeX for beginners</h3><p>We write reports with equations, tables, figures and references, and we make slides with the theme from my lab. You can use the starter files for your homework.</p><div class="mats"><a class="res" href="files/primers/latex-primer.pdf">Primer</a><a class="res" href="files/primers/latex-primer.pdf#page=24">Cheat sheet</a><a class="res" href="files/primers/latex-starter.zip">Starter files</a><a class="res" href="/assets/resources/cici-slides-v2.2.zip">Slide theme</a><a class="res" href="/assets/resources/cici-slides-manual.pdf">Slides manual</a></div></div>
</div>

<h2 id="syllabus">Syllabus</h2>
<div class="empty">The week-by-week syllabus will be posted here before the first class.</div>

<h2 id="books">Reference books</h2>
<p><mark>You do not need to buy a textbook.</mark> We read draft chapters of my book. The other books are for reference, and you can read all of them except Strang's free online.</p>
<div class="books">{"".join(f'<div class="card{" main" if i == 0 else ""}">' + (f'<a class="t" href="{u}">{e(t)}</a>' if u else f'<span class="t">{e(t)}</span>') + f'<span class="m">{e(m)}</span><span>{e(d)}</span></div>' for i, (t, m, d, u) in enumerate(books))}</div>

<h2 id="why">Why study mathematics in the age of AI</h2>
<div class="why">
<a href="files/why-study-mathematics.pdf"><img src="files/why-study-mathematics.png" width="850" height="1100" alt="The one-page report, Why study mathematics in the age of AI"></a>
<div><p>AI can now solve many mathematics problems for us. I wrote this page to explain why I still want you to learn the mathematics yourself.</p>
<p>You will read about a study in which high school students practiced with a chatbot and then took an exam without it. You will also see how much we can improve a small neural network in our first lab with one straight line.</p>
<div class="mats"><a class="res" href="files/why-study-mathematics.pdf">Read the page (PDF)</a></div></div>
</div>

<h2 id="classes">Classes</h2>
<p>We meet for 29 classes. Four of them are computer labs, and we do one after every four regular classes. <mark>For the computer labs, we meet in Room E319 of the Engineering Building</mark>, at our regular time. For each regular class, I will post lecture notes you can print, slides, a problem set and additional resources here. Under each title, I have written what you should be able to do after that class.</p>
<h3 id="example">Case study for the course: STS‑51‑F (Space Shuttle Challenger, July 1985)</h3>
<p>On July 29, 1985, the space shuttle Challenger took off from Florida with seven astronauts. Less than six minutes later, one of its three main engines shut down. The astronauts still reached orbit safely. The flight is called STS‑51‑F, where STS is short for Space Transportation System, and it is our example for the whole semester. In Class 1, I will fill the blackboard with the mathematics of this launch. Please don’t worry if you cannot follow it yet. We will learn it a little at a time, and in Class 29, you will write it on the board yourselves.</p>
<p>You may wonder why we study a space shuttle in a course on AI. We need much of the same mathematics for both. For example, we use gradients to find the best path to orbit, and we also use them to train neural networks. In the computer labs, we will build <a href="#system">an AI that could help the astronauts</a> on a flight like this one. As we learn more mathematics in class, we will use it to make our AI better, and we will test whether it really got better.</p>
{class_rows}

<h2 id="system">The AI we will build</h2>
<p>On STS-51-F, the engine was shut down 5 minutes and 43 seconds after liftoff, because two temperature sensors were reading too high. NASA's engineers later concluded that the sensors had probably failed. You can read <a href="https://ibiblio.org/apollo/Shuttle/Reports/Mission%20Reports/STS-51-F%20National%20Space%20Transportation%20System%20Mission%20Report.pdf">NASA's report on the flight</a>.</p>
<p>We will build an AI for a moment like that. With it, we want to work out whether the engine or the sensors have failed, and how sure we are. If we do lose an engine, we want to find a new path to orbit. We also want to explain our decision to the crew in plain English.</p>
<h3 id="versions">Three versions in every lab</h3>
<p>In every lab, we answer the same question in three ways and compare the results.</p>
<ol class="rules">
<li><strong>Plain AI.</strong> We put everything we have into one neural network, and we tell it nothing about the shuttle.</li>
<li><strong>A chatbot.</strong> We put the same information into a prompt for Claude, ChatGPT or Gemini.</li>
<li><strong>Our version.</strong> We use the mathematics we have learned to choose what we give the AI, what it has to learn, and what we can work out ourselves.</li>
</ol>
<p>I have done trial runs of all four labs, and these are my results for the first and the third version.</p>
<div class="trial"><table class="cmp"><thead><tr><th>My trial runs, in simulation</th><th>Plain AI</th><th>Our version</th></tr></thead>{compare_rows}</table>
<p>In Lab 2, I trained the plain network on 1,000 flights. Our version needs none, but I left the wind out of it, and this is why we still have an error. In Lab 3, the plain network also broke the pressure limit in most runs.</p>
</div>
<p>I have not filled in the chatbot. The answers depend on the chatbot and the day, and you will find them out yourself.</p>
<p>Look at the rows where plain AI does well. A neural network can learn almost anything from enough examples, as long as we ask about things it has seen. <mark>We need mathematics when we have few examples, when we have limits we must keep, and when something happens for the first time.</mark></p>
<h3>How we keep the comparison fair</h3>
<ol class="rules">
<li>All three versions get the same information and the same test flights.</li>
<li>We also give plain AI more training flights, to see whether it catches up.</li>
<li>We ask the chatbot three times, each time in a new chat. We write down its name, the date and all three results.</li>
<li>Before each test, we write down which number we expect to improve and why.</li>
<li>If our version wins, we take the mathematics out and test once more, to make sure that it was the reason.</li>
</ol>
<p><mark>You get credit for improvements you can explain with mathematics.</mark> You also get credit for an honest report when plain AI or the chatbot wins.</p>

<h2 id="labs">Computer labs</h2>
<p>In the four computer labs, we simulate a launch and build our AI. For the launch, we use NASA's data from Discovery's flight on July 4, 2006 (STS-121), because NASA has published data for the whole climb. For the engine failure, we go back to Challenger's flight in 1985.</p>
<p><mark>You will need your code from each lab in the next one</mark>, so keep your files.</p>
<div class="labs">
{lab_cards}
</div>

<h2 id="trip">Field trip</h2>
<p>After Class 20, we visit Launch Site One, Blue Origin's launch facility north of Van Horn, Texas. Blue Origin flew its New Shepard rocket from there 38 times. We will have finished all four labs by then.</p>
<ul class="slots">
<li><span class="wk">When</span><span class="nt">One weekend after Class 20</span>{soon("Date announced in class")}</li>
<li><span class="wk">Travel</span><span class="nt">Transportation, forms, and what to bring</span>{soon()}</li>
</ul>

<h2 id="homework">Homework</h2>
<p>There are five homework assignments. Solutions go up after each due date. In Homework 4, you will design a hypothesis test for a question that affects all of us, which is how to grade homework fairly when students can use AI.</p>
<ul class="slots">{hw_rows}</ul>

<h2 id="midterm">Midterm</h2>
<p>The midterm is on {long_date(midterm_day)}, in our regular room and at our regular time, right after Class 17. It is open notes, and you do it without AI. Bring your notes printed on paper. Some of the problems will be close to problems from the homework.</p>
<ul class="slots">
<li><span class="wk">Exam</span><span class="nt">Midterm exam</span>{soon("Posted after the exam")}</li>
<li><span class="wk">Key</span><span class="nt">Midterm solutions</span>{soon("Posted after grading")}</li>
</ul>

<h2 id="final">Final project</h2>
<p>For the final project, you put all four labs together into one AI. You also improve one part of it with mathematics that we learn after Lab 4. Here are three ideas. The propellant sways in the tank, and you could use Fourier analysis to remove this from the readings. The three engines are alike, and you could use that to train your network with fewer flights. You could also train a small language model to explain the decision to the crew.</p>
<p>In my trial run, a simple neural network was right about the engine on 50% of the flights, and it reached orbit on 7% of the flights that could still make it. With all four labs together, I got 94% and 91%.</p>
<p>Then you write a paper about your AI, make slides, and present your work. <mark>You present without AI.</mark> For the paper, please follow the technical writing framework that we use in the CICI (Computational Intelligence for Collective Impact) Lab.</p>
<p>In our last class, I will give you a kind of failure you have not seen before, and we will see how well your AI does. After that, you will give your presentation and take an oral final exam.</p>
<ul class="slots">
<li><span class="wk">Brief</span><span class="nt">What to build, test, write and turn in</span><a class="res" href="files/final-project/final-project.pdf">Project description</a></li>
<li><span class="wk">Paper</span><span class="nt">CICI Lab Technical Writing Framework</span><a class="res" href="files/final-project/cici-lab-writing-framework.pdf">Framework</a><a class="res" href="files/primers/latex-starter.zip">LaTeX starter</a></li>
<li><span class="wk">Slides</span><span class="nt">CICI Slides</span><a class="res" href="/assets/resources/cici-slides-v2.2.zip">Theme (.zip)</a><a class="res" href="/assets/resources/cici-slides-manual.pdf">Manual</a></li>
<li><span class="wk">Dates</span><span class="nt">Proposal, paper, slides and presentation</span>{soon()}</li>
</ul>

<h2 id="policies">Course policies</h2>
<dl class="pol">{"".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in policies)}</dl>
'''
OUT.write_text(page)
print("wrote", OUT)
