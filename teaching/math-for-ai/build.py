# Builds index.html (the Mathematics for AI course page) from the text below.
# Run: python3 build.py   (from this folder). Jekyll then wraps it in the site layout.
import html, pathlib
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
 ("AI assistants", "Use them as you would a fast, well-read classmate who is sometimes wrong. Ask them to explain a symbol, check your algebra or help debug code. You are responsible for every equation and every line of code you turn in, and I may ask you to read one of your equations aloud and explain it in my office. The midterm is done without AI tools, because it measures your own reading."),
 ("Attendance", "Outdoor sessions and the field trip are class meetings. If you have to miss one, tell me at least a day ahead when you can, and I will give you the data and a short make-up task."),
 ("Late work", "You have three late days to spend across the homework, in whole days, with no questions asked. After that, late homework loses 10% per day. The midterm and the final project have no late days."),
 ("Collaboration", "Talk about anything with anyone. Write your own code and your own words, and name in your write-up anyone who helped you."),
 ("Accommodations", "If you have a disability that affects your work in this course, including the outdoor parts, contact UTEP's Center for Accommodations and Support Services (CASS) and then come see me. Every outdoor activity has a version that works for you."),
 ("Academic integrity", "Work you submit must be your own, as described in UTEP's Handbook of Operating Procedures. I report suspected violations to the Office of Student Conduct and Conflict Resolution."),
 ("Changes", "This page and the syllabus may change during the semester. I will announce any change in class and on Blackboard at least a week before it takes effect."),
]
facts = [("Course", "ECE 4390 / 5390 / 6390 · 3 credits"), ("Term", "Spring 2027"), ("Meets", "Tuesday and Thursday, 9:00 to 10:20 am"),
         ("Room", "Classroom Building C304"), ("Instructor", "Prof. Suhas Sreehari"), ("Office", "E315, Engineering Building"),
         ("Office hours", "To be announced in the first week"), ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')]
sections = [("outcomes","Learning outcomes"),("prereq","Prerequisites"),("syllabus","Syllabus"),("books","Reference books"),
            ("notes","Class notes"),("homework","Homework"),("midterm","Midterm"),("final","Final project"),("policies","Policies")]

def soon(label="Posted soon"):
    return f'<span class="soon">{label}</span>'

notes_rows = "".join(f'<li><span class="wk">Week {w}</span><span class="nt">Notes for week {w}</span>{soon()}</li>' for w in range(1, 16))
hw_rows = "".join(f'<li><span class="wk">HW {k}</span><span class="nt">Homework {k}</span>{soon("Assignment soon")}{soon("Solutions after the due date")}</li>' for k in range(1, 6))

page = f'''---
layout: default
title: Mathematics for Artificial Intelligence
description: Mathematics for Artificial Intelligence (ECE 4390/5390/6390), Spring 2027, The University of Texas at El Paso. Prof. Suhas Sreehari.
permalink: /teaching/math-for-ai/
---
<style>
.course .crumb{{font-size:.9em;color:var(--text-light);margin-bottom:22px}}
.course .crumb a{{color:var(--text-light)}}
.course .hero{{position:relative;margin-bottom:8px}}
.course .hero .eq{{position:absolute;right:0;top:-6px;font:italic 64px/1.05 "Source Serif 4",Georgia,serif;color:var(--border-color);text-align:right;pointer-events:none;user-select:none}}
.course .hero .eq b{{color:var(--link-color);font-weight:400}}
.course .hero > *:not(.eq){{position:relative}}
.course .code{{color:var(--link-color);font-weight:600;margin-bottom:10px}}
.course h1{{max-width:15ch}}
.course .lead{{font-size:1.1em;max-width:62ch}}
.course .facts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:1px;background:var(--border-color);border:1px solid var(--border-color);border-radius:12px;overflow:hidden;margin:26px 0 22px}}
.course .facts div{{background:var(--bg-light);padding:12px 14px}}
.course .facts dt{{font-size:.8em;color:var(--text-light)}}
.course .facts dd{{margin:0;font-weight:500;color:var(--primary-color)}}
.course .jump{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}}
.course .jump a{{display:inline-flex;align-items:center;min-height:36px;padding:4px 12px;border:1px solid var(--border-color);border-radius:999px;color:var(--text-color);text-decoration:none;font-size:.88em;font-weight:500}}
.course .jump a:hover{{border-color:var(--highlight-line);background:var(--highlight);color:var(--link-color)}}
.course section{{scroll-margin-top:20px}}
.course ol.outcomes{{counter-reset:o;list-style:none;margin:0;padding:0;display:grid;gap:10px}}
.course ol.outcomes li{{counter-increment:o;background:var(--bg-light);border:1px solid var(--border-color);border-radius:10px;padding:13px 16px 13px 54px;position:relative;margin:0}}
.course ol.outcomes li::before{{content:counter(o);position:absolute;left:15px;top:12px;width:26px;height:26px;border-radius:50%;background:var(--accent-color);color:var(--accent-ink);font:700 13px/26px Montserrat,sans-serif;text-align:center}}
.course .two{{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.course .card{{background:var(--bg-light);border:1px solid var(--border-color);border-radius:12px;padding:18px 20px}}
.course .card h3{{margin-top:0}}
.course .card p:last-child{{margin-bottom:0}}
.course .empty{{border:2px dashed var(--border-color);border-radius:12px;padding:30px 20px;text-align:center;color:var(--text-light)}}
.course .books{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}}
.course .books .card{{display:flex;flex-direction:column;gap:5px}}
.course .books .t{{font-weight:600;color:var(--primary-color)}}
.course .books a.t{{color:var(--link-color)}}
.course .books .m{{color:var(--text-light);font-size:.85em}}
.course .books .main{{border-color:var(--highlight-line);background:var(--highlight)}}
.course ul.slots{{list-style:none;margin:0;padding:0;border:1px solid var(--border-color);border-radius:12px;overflow:hidden;display:grid;gap:1px;background:var(--border-color)}}
.course ul.slots li{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:11px 16px;background:var(--bg-light);margin:0}}
.course .notes ul.slots{{grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr))}}
.course .wk{{font:700 .85em Montserrat,sans-serif;color:var(--link-color);min-width:60px}}
.course .nt{{flex:1 1 150px;color:var(--primary-color)}}
.course .soon{{font-size:.8em;color:var(--text-light);border:1px solid var(--border-color);border-radius:999px;padding:2px 10px}}
.course dl.pol{{display:grid;gap:10px;margin:0}}
.course dl.pol div{{background:var(--bg-light);border:1px solid var(--border-color);border-radius:10px;padding:14px 18px}}
.course dl.pol dt{{font:700 1em Montserrat,sans-serif;color:var(--primary-color);margin-bottom:3px}}
.course dl.pol dd{{margin:0}}
@media(max-width:1100px){{.course .hero .eq{{display:none}}}}
html.paper .course .hero .eq{{display:none}}
</style>

<div class="course">
<p class="crumb"><a href="{{{{ '/teaching/' | relative_url }}}}">Teaching</a> › Mathematics for Artificial Intelligence</p>

<div class="hero">
<div class="eq" aria-hidden="true">∇<b>L</b>(θ)<br>p(x|<b>z</b>)</div>
<p class="code">ECE 4390 / 5390 / 6390 · Spring 2027</p>
<h1>Mathematics for Artificial Intelligence</h1>
<p class="lead">In this course, you will learn to read and write the mathematics that AI is built from, across classical machine learning, deep learning, reinforcement learning, world models and language models. By the end, you should be able to open a paper, look at an equation and read it as a sentence, and to take something you observed with your own eyes and write it as an equation a computer can learn from.</p>
</div>

<dl class="facts">{"".join(f'<div><dt>{e(k)}</dt><dd>{v if "<a " in v else e(v)}</dd></div>' for k, v in facts)}</dl>

<nav class="jump" aria-label="Course sections">{"".join(f'<a href="#{i}">{e(n)}</a>' for i, n in sections)}</nav>

<section id="outcomes">
<h2>Learning outcomes</h2>
<p>When you finish this course, you will be able to:</p>
<ol class="outcomes">{"".join(f"<li>{e(o)}</li>" for o in outcomes)}</ol>
</section>

<section id="prereq">
<h2>Prerequisites</h2>
<div class="two">
<div class="card"><h3>What you need</h3><p>Calculus II and one programming course in any language. Linear algebra helps, but we build it from the beginning. You will also need a laptop that runs Python 3 with NumPy, Matplotlib and PyTorch. Google Colab works if your laptop is old or has no GPU.</p></div>
<div class="card"><h3>Who the course is for</h3><p>ECE 4390 is for upper-level undergraduates, and ECE 5390 and 6390 are for graduate students. The course counts toward your degree as an ECE elective. Students from computer science and the physical sciences are welcome.</p></div>
</div>
</section>

<section id="syllabus">
<h2>Syllabus</h2>
<div class="empty">The week-by-week syllabus will be posted here before the first class.</div>
</section>

<section id="books">
<h2>Reference books</h2>
<p>You do not need to buy a textbook. Our readings come from draft chapters of my book. The other books are references, and all of them except Strang's are free to read online.</p>
<div class="books">{"".join(f'<div class="card{" main" if i == 0 else ""}">' + (f'<a class="t" href="{u}">{e(t)}</a>' if u else f'<span class="t">{e(t)}</span>') + f'<span class="m">{e(m)}</span><span>{e(d)}</span></div>' for i, (t, m, d, u) in enumerate(books))}</div>
</section>

<section id="notes" class="notes">
<h2>Class notes</h2>
<p>Notes for each week go up after the week's classes.</p>
<ul class="slots">{notes_rows}</ul>
</section>

<section id="homework">
<h2>Homework</h2>
<p>There are five homework assignments. Solutions go up after each due date.</p>
<ul class="slots">{hw_rows}</ul>
</section>

<section id="midterm">
<h2>Midterm</h2>
<p>The midterm is open notes. Bring your notes printed on paper.</p>
<ul class="slots">
<li><span class="wk">Exam</span><span class="nt">Midterm exam</span>{soon("Date announced in class")}</li>
<li><span class="wk">Key</span><span class="nt">Midterm solutions</span>{soon("Posted after grading")}</li>
</ul>
</section>

<section id="final">
<h2>Final project</h2>
<p>The course ends with a final project and an oral final exam that includes a presentation of your project.</p>
<ul class="slots">
<li><span class="wk">Brief</span><span class="nt">Project description and topics</span>{soon()}</li>
<li><span class="wk">Dates</span><span class="nt">Proposal, presentation and report deadlines</span>{soon()}</li>
<li><span class="wk">Oral</span><span class="nt">Oral final exam and presentation schedule</span>{soon()}</li>
</ul>
</section>

<section id="policies">
<h2>Course policies</h2>
<dl class="pol">{"".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in policies)}</dl>
</section>
</div>
'''
OUT.write_text(page)
print("wrote", OUT)
