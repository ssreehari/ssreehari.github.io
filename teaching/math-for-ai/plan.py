# The plan for the semester: calendar, readings, due dates and grading.
# build.py (the course page) and syllabus.py (the syllabus PDF) both read this file, so change a date only here.
from datetime import date, timedelta

# UTEP Spring 2027 (registrar): classes January 19 to May 6, spring break March 15 to 19, drop deadline April 2,
# final examinations May 10 to 14. The examination for TR 9:00 to 10:20 is on May 11, 10:00 am to 12:45 pm.
START, END = date(2027, 1, 19), date(2027, 5, 6)
BREAK = (date(2027, 3, 15), date(2027, 3, 19))
FINAL_DAY, FINAL_TIME = date(2027, 5, 11), "10:00 am to 12:45 pm"
LAB_AT = {5: 1, 10: 2, 15: 3, 20: 4}      # class number: lab number
MIDTERM_AFTER, TRIP_AFTER = 17, 20
# The second midterm is one week after the first, outside the class time. The higher score counts.
MIDTERM2, MIDTERM2_TIME = date(2027, 4, 1), "3:30 to 4:50 pm"

def calendar():
    """All Tuesday and Thursday meetings as (week, date), without spring break."""
    out, d, week = [], START, 1
    while d <= END:
        off = BREAK[0] <= d <= BREAK[1]
        if d.weekday() == 1 and d > START and not off: week += 1
        if d.weekday() in (1, 3) and not off: out.append((week, d))
        d += timedelta(1)
    return out

def numbered():
    """(class number or "midterm", week, date) for every meeting."""
    out, k = [], 0
    for week, d in calendar():
        if k == MIDTERM_AFTER and not any(c == "midterm" for c, _, _ in out):
            out.append(("midterm", week, d)); continue
        k += 1; out.append((k, week, d))
    return out

DAY = {c: d for c, _, d in numbered()}
long_date = lambda d: f"{d:%A}, {d:%B} {d.day}"
short_date = lambda d: f"{d:%b} {d.day}"

PARTS = [(1, "Data and models"), (6, "Linear algebra and motion"), (11, "Optimization and training"),
         (16, "Probability and decisions"), (21, "The mathematics of modern AI")]

# Book chapters for each part of the course (The Book of Mathematical Fluency)
CHAPTERS = {1: "1 to 4", 6: "5 to 7", 11: "7", 16: "8", 21: "7, 9, 10, and 13"}

# Reading before each class: minutes, then (source, section, link) for each piece. The minutes are estimated from the
# length of the text, at 125 words a minute and 25 seconds for each displayed equation.
D2L, MML = "Dive into Deep Learning", "Mathematics for Machine Learning"
_d = "https://d2l.ai/chapter_"
_m = "https://mml-book.github.io/book/mml-book.pdf"
PRE = {
 1: (20, [("Why study mathematics in the age of AI", "the whole page", "files/why-study-mathematics.pdf"), ("Syllabus", "Sections 1 to 6", "files/syllabus.pdf")]),
 2: (20, [("Ideal Rocket Equation", "NASA Glenn Research Center", "https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/"), ("Python primer", "Sections 1 and 2", "https://ssreehari.github.io/resources/#learning")]),
 3: (20, [(D2L, "Section 2.1.1", _d + "linear-regression/linear-regression.html"), ("Python primer", "Section 13", "https://ssreehari.github.io/resources/#learning")]),
 4: (25, [("Abstract Algebra (Judson)", "Section 1.1, on proofs", "http://abstract.ups.edu/aata/"), ("Deep Learning (Goodfellow)", "Section 6.1, on XOR", "https://www.deeplearningbook.org/contents/mlp.html")]),
 5: (20, [("Lab 1 manual", "the three problems to solve before the lab, and Part 1", "files/lab-1/lab-1-manual.pdf")]),
 6: (20, [(D2L, "Section 21.1.1", _d + "mdl-linear-algebra/mdl-geometry-linear-algebraic-ops.html")]),
 7: (20, [(D2L, "Section 21.2.1.1", _d + "mdl-linear-algebra/mdl-linear-maps.html"), (MML, "pages 91 and 92", _m)]),
 8: (20, [("Euler's Method", "Paul's Online Notes", "https://tutorial.math.lamar.edu/Classes/DE/EulersMethod.aspx")]),
 9: (20, [(D2L, "Section 21.3.1.1", _d + "mdl-linear-algebra/mdl-eigendecomposition.html"), (MML, "pages 119 to 121", _m)]),
 10: (20, [("Lab 2 manual", "the problems to solve before the lab, and Part 1", "")]),
 11: (20, [(D2L, "Sections 1.4.1 and 1.4.2", _d + "preliminaries/calculus.html"), (MML, "pages 227 and 228", _m)]),
 12: (20, [(D2L, "Section 22.3.1", _d + "mdl-calculus/mdl-chain-rule-graphs.html"), (D2L, "Sections 4.3.1 and 4.3.2", _d + "multilayer-perceptrons/backprop.html")]),
 13: (20, [(MML, "Section 7.2, pages 233 to 236", _m)]),
 14: (20, [(D2L, "Section 4.4.1", _d + "multilayer-perceptrons/numerical-stability-and-init.html"), (D2L, "Sections 2.6.1 and 2.6.2", _d + "linear-regression/generalization.html")]),
 15: (20, [("Lab 3 manual", "the problems to solve before the lab, and Part 1", "")]),
 16: (15, [(D2L, "Section 1.6, without 1.6.4", _d + "preliminaries/probability.html")]),
 17: (20, [(D2L, "Sections 24.6.1, 24.6.2.2, and 24.6.2.3", _d + "mdl-probability-statistics/mdl-maximum-likelihood.html")]),
 18: (20, [(D2L, "Sections 24.5.2.1 to 24.5.2.3, 24.5.3.1, and 24.5.3.2", _d + "mdl-probability-statistics/mdl-statistics.html")]),
 19: (20, [("Spinning Up in Deep RL", "Part 1, from States and Observations to The RL Problem", "https://spinningup.openai.com/en/latest/spinningup/rl_intro.html")]),
 20: (20, [("Lab 4 manual", "the problems to solve before the lab, and Part 1", "")]),
 21: (20, [("An Interactive Guide to the Fourier Transform", "the first four sections", "https://betterexplained.com/articles/an-interactive-guide-to-the-fourier-transform/"), (D2L, "Sections 6.2.1 and 6.2.2", _d + "convolutional-neural-networks/conv-layer.html")]),
 23: (20, [(D2L, "Section 10.1.1", _d + "attention/queries-keys-values.html"), (D2L, "Section 10.2.1", _d + "attention/attention-scoring.html")]),
 25: (20, [("World Models (Ha and Schmidhuber)", "Introduction, Agent Model, and Cheating the World Model", "https://worldmodels.github.io/")]),
 27: (25, [("Your presentation", "one practice run with your House", ""), ("Your drills", "one part of the course, agreed with your House", "")]),
 28: (20, [("Neural Networks, Manifolds, and Topology (Olah)", "from the beginning through Links and Homotopy", "https://colah.github.io/posts/2014-03-NN-Manifolds-Topology/")]),
 29: (25, [("How to Read a Paper (Keshav)", "the whole article", "https://www.read.seas.harvard.edu/cs161/2019/pdf/keshav16how.pdf"), ("Your own notes", "the learning outcome that you are least sure about", "")]),
}

# Flipped classes: (minutes, source, sections, link). We spend the class on discussion and three problems.
FLIPPED = {
 22: [(40, D2L, "Section 25.1, from the beginning through 25.1.3.2, without 25.1.1.3 and 25.1.2.4", _d + "mdl-information-theory/mdl-information-theory.html"),
      (10, D2L, "Sections 3.1.1.3 and 3.1.2, on softmax and the cross-entropy loss", _d + "linear-classification/softmax-regression.html"),
      (35, "Information Theory, Inference, and Learning Algorithms (MacKay)", "Sections 2.4 to 2.7, from page 32 to page 36", "http://www.inference.org.uk/itprnn/book.pdf"),
      (45, "Preparation sheet", "the five questions below", "")],
 24: [(35, "Distilling the Knowledge in a Neural Network (Hinton, Vinyals, and Dean)", "Sections 1 to 3 and Section 8", "https://arxiv.org/abs/1503.02531"),
      (10, D2L, "Section 25.1.3.4, on distillation", _d + "mdl-information-theory/mdl-information-theory.html"),
      (35, "A Survey of Quantization Methods (Gholami and others)", "Sections III.A to III.F, pages 4 to 8", "https://arxiv.org/abs/2103.13630"),
      (15, "Quantization guide (Hugging Face)", "from Theory through Calibration", "https://huggingface.co/docs/optimum/concept_guides/quantization"),
      (15, "LoRA (Hu and others)", "Sections 1 and 4.1", "https://arxiv.org/abs/2106.09685"),
      (45, "Preparation sheet", "the five questions below", "")],
 26: [(55, "Abstract Algebra (Judson)", "Sections 3.1, 3.2, and 3.3", "http://abstract.ups.edu/aata/"),
      (15, "Abstract Algebra (Judson)", "Section 5.2, on dihedral groups", "http://abstract.ups.edu/aata/"),
      (15, D2L, "Sections 6.1.1 and 6.1.2", _d + "convolutional-neural-networks/why-conv.html"),
      (20, "Group Equivariant Convolutional Networks (Cohen and Welling)", "Sections 1, 2, 4.1, and 4.2", "https://arxiv.org/abs/1602.07576"),
      (45, "Preparation sheet", "the five questions below", "")],
}
FLIPPED_WHAT = {22: "Entropy, cross-entropy, and KL divergence", 24: "Small language models, distillation, and quantization", 26: "Symmetry and groups"}

# The four Houses are named after Norse gods: name, major color, minor color, the two color names, and the animal.
# The pictures are in files/houses/.
HOUSES = {"raven": ("House Odin", "#14171B", "#F2F3F6", "black and white"), "wolf": ("House Tyr", "#2A1249", "#CDD2DC", "purple and silver"),
          "serpent": ("House Loki", "#29150A", "#8FBF78", "brown and green"), "falcon": ("House Freya", "#D8640F", "#14100C", "orange and black")}
# The words of each House, and the Old Norse line behind them, from Grímnismál (20), Hávamál (15, shortened), Völuspá (50) and Hávamál (76)
WORDS = {"raven": ("Seek the unknown", "Leita ins ókunna"), "wolf": ("We face the wolf", "Hugalt ok vígdjarft"),
         "serpent": ("When we move, the seas rise", "Ormr knýr unnir"), "falcon": ("To Ásgard, the stars, and beyond", "Til Ásgarðs, til stjarna ok lengra")}
CUP = 27               # the Mímir Cup is in place of a regular class, two weeks before final examinations
BONUS_MAX = 5          # points, added after any curve

OUTSIDE = {
 2: "We launch water rockets, and we use the measurements in Class 3.",
 11: "We look for the lowest point of a slope, using only the slope under our feet.",
 19: "We learn a policy by hand on a chalk grid.",
 23: "We calculate attention by hand, with one student for each word.",
 25: "We film a thrown ball, and we train a simulator on the video.",
}

# Homework: title, classes covered, day assigned, day due
HW = {1: ("Logarithms, least squares, and logic", "2 to 4", date(2027, 1, 26), date(2027, 2, 4)),
      2: ("Vectors, matrices, differential equations, and the SVD", "6 to 9", date(2027, 2, 11), date(2027, 2, 25)),
      3: ("Gradients, backpropagation, constraints, and training", "11 to 14", date(2027, 2, 25), date(2027, 3, 11)),
      4: ("Hypothesis testing", "16 to 18", date(2027, 3, 30), date(2027, 4, 15)),
      5: ("Fourier analysis, convolution, and attention", "21 and 23", date(2027, 4, 15), date(2027, 4, 29))}
LAB_DUE = {1: date(2027, 2, 11), 2: date(2027, 3, 4), 3: date(2027, 3, 30), 4: date(2027, 4, 22)}
PROPOSAL, CODE, PAPER = date(2027, 4, 22), date(2027, 5, 6), date(2027, 5, 10)
MIDTERM_BACK, MIDTERM2_BACK = date(2027, 3, 30), date(2027, 4, 8)

DUE = [(d[3], f"Homework {n}") for n, d in HW.items()] + [(d, f"Lab {n} report") for n, d in LAB_DUE.items()]
DUE += [(PROPOSAL, "Project proposal"), (CODE, "Project code"), (PAPER, "Paper and slides")]
DUE.sort()

GRADES = [("Midterm", 40, "Two exams without AI. The higher score counts."), ("Final project presentation", 25, "In the final exam period, without AI"),
          ("Computer labs", 24, "Four lab reports, 6 points each"), ("Homework", 10, "Five assignments, 2 points each"),
          ("Assessment test", 1, "For taking the test before Class 1. The result does not count.")]
SCALE = "A for 90 points and above, B for 80, C for 70, D for 60, and F below 60"

# Checks
assert date(2027, 5, 10) - timedelta(14) <= DAY[CUP] <= date(2027, 5, 10) - timedelta(10)      # two weeks before finals week
assert sum(w for _, w, _ in GRADES) == 100
assert DAY[29] == END and DAY["midterm"] == date(2027, 3, 25) and MIDTERM2 - DAY["midterm"] == timedelta(7)
class_days = {d for _, d in calendar()}
assert all(d in class_days for d, _ in DUE if d != PAPER)
for n, (_, cov, out, due) in HW.items():                     # everything is taught before it is due
    assert out in class_days and out < due and DAY[int(cov.split()[-1])] < due, n
for c, n in LAB_AT.items(): assert (LAB_DUE[n] - DAY[c]).days >= 7
for k in range(1, 30): assert (k in PRE) != (k in FLIPPED), k   # every class has a reading
for k, r in FLIPPED.items(): assert 120 <= sum(m for m, *_ in r) <= 180 and DAY[k].weekday() == 1, k   # 2 to 3 hours, on a Tuesday
