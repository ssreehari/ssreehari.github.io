"""Builds the CICI Lab site. Edit the content below, then run: python3 build.py"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
LOGO = (ROOT / "assets" / "logo-inline.svg.txt").read_text()
PI_SITE = "https://ssreehari.github.io"
TEACH = PI_SITE + "/teaching/"
EMAIL = "ssreehari@utep.edu"

PAGES = [("index.html", "About"), ("research.html", "Research"), ("members.html", "Members"),
         ("teaching.html", "Teaching"), ("resources.html", "Resources"), ("contact.html", "Contact")]

e = html.escape
import time
VER = time.strftime("%Y%m%d%H%M")  # changes on every build, so browsers fetch the new stylesheet

STRIPES = '''<div class="stripes" aria-hidden="true" style="position:absolute;top:0;right:0;bottom:0;width:min(46%,560px);overflow:hidden"><svg viewBox="0 0 700 900" preserveAspectRatio="xMaxYMin slice" width="100%" height="100%"><polygon points="150,0 152,0 -217,900 -219,900" style="fill:var(--stripe-b)" opacity="1"></polygon><polygon points="196,0 206,0 -163,900 -173,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="262,0 308,0 -61,900 -107,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="330,0 333,0 -36,900 -39,900" style="fill:var(--accent2)" opacity="0.45"></polygon><polygon points="352,0 367,0 -2,900 -17,900" style="fill:var(--accent2)" opacity="0.9"></polygon><polygon points="392,0 394,0 25,900 23,900" style="fill:var(--stripe-b)" opacity="1"></polygon><polygon points="430,0 460,0 91,900 61,900" style="fill:var(--stripe-b)" opacity="0.8"></polygon><polygon points="486,0 490,0 121,900 117,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="520,0 630,0 261,900 151,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="648,0 654,0 285,900 279,900" style="fill:var(--accent2)" opacity="0.35"></polygon><polygon points="672,0 674,0 305,900 303,900" style="fill:var(--stripe-b)" opacity="1"></polygon></svg></div>'''

def page(fname, title, desc, body):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == fname else ""}>{n}</a>' for f, n in PAGES)
    full = "CICI Lab" if fname == "index.html" else f"{title} · CICI Lab"
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="claude:search" content="The CICI Lab website: a research group page with about, research, members, teaching, resources and contact pages, in white or charcoal with Greek blue and light Greek blue. Visitors read about projects, publications and courses, and find talks and learning material.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="assets/cici-logo-charcoal.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,500;0,600;1,500&family=Montserrat:ital,wght@0,200;0,600;0,700;0,800;0,900;1,800&display=swap" rel="stylesheet">
<script>try{{var d=document.documentElement,t=localStorage.getItem('cici-theme');if(t)d.setAttribute('data-theme',t)}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/style.css?v={VER}">
</head>
<body>
<div class="paperbar" role="region" aria-label="Print version">
<span>This is the print version, on a white background.</span>
<button class="btn" id="paper-print" type="button">Print</button>
<button class="btn ghost" id="paper-back" type="button">Back to the screen version</button>
</div>
<header class="top"><div class="top-bars" aria-hidden="true"><svg viewBox="0 0 700 900" preserveAspectRatio="xMaxYMin slice" width="100%" height="100%"><polygon points="150,0 152,0 -217,900 -219,900" style="fill:var(--stripe-b)" opacity="1"></polygon><polygon points="196,0 206,0 -163,900 -173,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="262,0 308,0 -61,900 -107,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="330,0 333,0 -36,900 -39,900" style="fill:var(--accent2)" opacity="0.45"></polygon><polygon points="352,0 367,0 -2,900 -17,900" style="fill:var(--accent2)" opacity="0.9"></polygon><polygon points="392,0 394,0 25,900 23,900" style="fill:var(--stripe-b)" opacity="1"></polygon><polygon points="430,0 460,0 91,900 61,900" style="fill:var(--stripe-b)" opacity="0.8"></polygon><polygon points="486,0 490,0 121,900 117,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="520,0 630,0 261,900 151,900" style="fill:var(--stripe-a)" opacity="1"></polygon><polygon points="648,0 654,0 285,900 279,900" style="fill:var(--accent2)" opacity="0.35"></polygon><polygon points="672,0 674,0 305,900 303,900" style="fill:var(--stripe-b)" opacity="1"></polygon></svg></div><div class="wrap">
<a class="brand" href="index.html" aria-label="CICI Lab, Computational Intelligence for Collective Impact, home">{LOGO}<span class="brand-x" aria-hidden="true">Computational Intelligence<br>for <em>Collective</em> Impact</span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<div class="modes">
<button class="mode-btn" type="button" data-toggle="theme" aria-label="Switch to light mode" title="Switch to light mode"><svg viewBox="0 0 24 24" aria-hidden="true"><g class="i-moon"><path d="M20.5 13.2A8.5 8.5 0 1 1 10.8 3.5a6.6 6.6 0 0 0 9.7 9.7z"/></g><g class="i-sun"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></g></svg></button>
</div>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>CICI Lab · Department of Electrical and Computer Engineering · The University of Texas at El Paso</span>
<button class="btn ghost print-it" type="button">Print this page</button>
</div></footer>
<div class="dlg" id="print-ask" role="dialog" aria-modal="true" aria-labelledby="print-q">
<div class="box">
<h2 id="print-q">Do you really want to print this page?</h2>
<p>Save paper, save the planet. You can always find the latest version online, and it is easy to read on a phone.</p>
<p class="muted">If you still need a paper copy, we will switch the page to a white background first to save ink.</p>
<div class="row">
<button class="btn ghost" id="print-no" type="button">Keep it on screen</button>
<button class="btn" id="print-yes" type="button">Show the print version</button>
</div>
</div>
</div>
<script src="assets/site.js?v={VER}"></script>
</body>
</html>
'''

def hero(kicker, h1, lead, stripes=True):
    return f'''<section class="hero" style="position:relative;overflow:hidden">{STRIPES if stripes else ""}<div class="wrap">
<p class="kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div></section>'''

def band(inner, alt=False, id=None):
    i = f' id="{id}"' if id else ""
    return f'<section class="band{" alt" if alt else ""}"{i}><div class="wrap">{inner}</div></section>'

# ---------------------------------------------------------------- shared content
TOPICS = [
    ("Small reasoning models on everyday devices", "We want models that can reason well without memorizing much, and that are small enough for a phone or a laptop."),
    ("Learning without sharing data", "We work on separable and federated learning for places that cannot share their data, such as hospitals and field stations."),
    ("Multimodal sensing for ocean health", "We want to combine satellite images, whale tags, underwater recordings and weather data to study whales and the health of the ocean."),
    ("Computational imaging and inverse problems", "We reconstruct images in MRI and microscopy, often with Plug-and-Play Priors or Consensus Equilibrium."),
    ("Learning across patients to adapt cancer treatment", "We use the treatment records of many patients to suggest the next step for one patient."),
    ("Reliable agents built from small, tested parts", "We build AI agents from small parts that we can test one at a time and use again."),
    ("The energy and water cost of AI", "We measure how much energy and water we use when we run large models, and we look for ways to solve the same problems with much less."),
    ("Economics after generative AI", "We study how the economy may settle after new technologies, new regulation and new ways of life."),
]
def topics_html():
    return '<ul class="topics">' + "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in TOPICS) + "</ul>"

TOPICS_NOTE = (f'<p>If one of these is close to your work, please write to Prof. Sreehari at '
               f'<a href="mailto:{EMAIL}">{EMAIL}</a> with a few lines about your problem and your data. '
               'We are glad to hear from academic groups, agencies, clinicians, conservation organizations and companies.</p>')

# ---------------------------------------------------------------- About
pillars = [
    ("Sustainable and responsible AI", "We build small models in which we keep reasoning apart from memorized facts. We can run them on phones and laptops, with far less power and water than we need for the models in data centers."),
    ("Planetary health", "We are starting a research program on the ocean. We will use satellite images, whale tags and underwater sound to study where whales go, and how their behavior changes because of what people do."),
    ("Human technology", "We make images from incomplete measurements, for example in MRI. We also study how doctors can use the treatment records of many patients to care for a new one."),
]
news = [
    ("Dec 2026", "Prof. Sreehari presented the poster “Reasoning-Forward Models: Shrinking the Data Center Footprint of Super Intelligence by Separating Reasoning from Memorized Knowledge” at the AGU Fall Meeting in San Francisco."),
    ("2026", "Prof. Sreehari was selected by the National Academy of Engineering for the China-America Frontiers of Engineering symposium."),
    ("Spring 2027", f'Prof. Sreehari teaches <a href="{TEACH}math-for-ai/">Mathematics for Artificial Intelligence</a> (ECE 4390/5390/6390) at UTEP.'),
    ("Jan 2025", "Prof. Sreehari was elected to the IEEE technical committee on computational imaging."),
]
about = hero(
    "The University of Texas at El Paso · Electrical and Computer Engineering",
    "Computational Intelligence for <em>Collective</em> Impact",
    "At the CICI Lab, we develop computational methods for sustainable and responsible AI, for planetary health, "
    "and for human technology such as imaging and medicine. "
    "Our work ranges from small language models that run on everyday devices to multi-modal sensor fusion algorithms "
    "and inference for ocean and marine life health monitoring, cancer treatment and the economics of generative AI.")
about += band('<h2>Three areas of work</h2><div class="grid">' + "".join(
    f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in pillars) + "</div>")
questions = [
    ("Combining imperfect evidence",
     "We often have many sources of evidence, such as satellite images, animal tags and patient records, and none of them is very good alone. We study how to combine them, when we do better with all of them than with one good source, and how far we can trust the result. We also want to do this without moving all the data to one place."),
    ("Separating reasoning from knowledge",
     "People can reason well about a subject and look up the facts they have forgotten. We want to build small models that work in the same way."),
    ("Training small language models",
     "We study how to train language models that are small enough for a phone or a laptop and can still solve hard problems. We need much less energy and water to run them."),
    ("The economy after generative AI",
     "We study how the economy may settle after generative AI, and how this depends on new technologies, new ways of working, regulation and government action."),
]
about += band('<h2>Our research questions</h2>'
              '<p>These are the questions we work on now. You can read about our projects on the <a href="research.html">research page</a>.</p>'
              '<ul class="topics qs">' + "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in questions) + '</ul>', alt=True)
about += band('<h2>Recent</h2><ul class="clean">' + "".join(
    f'<li><span class="year">{e(d)}</span>{t if "<a " in t else e(t)}</li>' for d, t in news) + "</ul>")
about += band('<h2>Join the lab</h2>'
              '<p>We have <mark>two open PhD positions</mark>, and we take a few junior and senior undergraduates each year through the ECE undergraduate research program. '
              'In the lab, you will learn to speak mathematics fluently and to write clearly.</p>'
              '<p><a class="btn" href="apply.html">How to apply</a> <a class="btn ghost" href="contact.html">Contact the lab</a></p>', alt=True, id="join")

# ---------------------------------------------------------------- Research
projects = [
    ("ENTIRE: An Ensemble of Tiny Reasoners", "Active", "Sustainable AI",
     "In a large language model, facts and reasoning are stored together. This is one reason why these models are so large and expensive to run. In ENTIRE, we keep the two apart. "
     "We train a small model to reason in each field, such as physics, mathematics, biology or economics. When we get a question, we turn it into a graph with a small language model, "
     "and we choose the right expert for it. We look up facts only when we need them. If a model does not know the answer, we want it to say so. "
     "We hope to show that we can solve most reasoning problems with models small enough for a phone.",
     "First presented at the AGU Fall Meeting, December 2026."),
    ("AI for Everyone", "Active", "Sustainable AI",
     "Hospitals, field stations and companies often cannot share their data. We want to help them learn from each other anyway. In separable learning, the data stays at each site, and we share only the trained models. "
     "We also work on federated learning with differential privacy. Our main question is how to combine the small models from different sites into one model that works for everyone.", ""),
    ("Multimodal fusion for ocean health", "Starting 2027", "Planetary health",
     "We are starting a research program on the ocean. We will combine satellite images, whale tags, underwater recordings and weather data to map where whales are and how they migrate. "
     "We begin with the North Atlantic right whale, and with the Rice's whales and sperm whales of the Gulf of Mexico. We want to help plan shipping routes that are safer for whales and cost only a little more. "
     "We also want to work out the smallest change in human activity that would make a part of the ocean healthier.", ""),
    ("Atomic Agents: Light, Testable, Reusable", "Active", "Sustainable AI",
     "When an AI agent fails, it is often hard to find out why. We build agents from small parts that we call atoms. In each atom, we make one decision or one call to the outside world. "
     "We fix its inputs and outputs and give it a post-condition, so that we can test it by itself. We choose our atoms from the logs of earlier agents, and we build new agents from them. "
     "This is joint work with Shruthi Kubatur.", ""),
    ("Learning the rules of cancer evolution", "In development", "Human technology",
     "We learn from the treatment records of many patients, and we use this to suggest the next step for one patient. We are starting with lung cancer. "
     "A cancer evolves separately in each person, but doctors can learn from all of their patients, and we want to use that advantage. "
     "This is joint work with Daniel Heller (Memorial Sloan Kettering Cancer Center).", ""),
    ("Tracing artifacts in generated images", "Active", "Human technology",
     "In a diffusion model, we make an image in many small steps. Sometimes we see something in the image that should not be there. "
     "We trace it back to the step where it first appeared, and to the assumption we made about the image in that step. We can then correct the step.", ""),
    ("Acoustic treatment for solid tumors", "Planned", "Human technology",
     "We plan to study how to treat solid tumors with focused ultrasound, with a treatment plan for each patient. We will begin this work in the lab's third year.", ""),
    ("Economics after generative AI", "Early stage", "Collective impact",
     "We study how the economy may settle after generative AI, as we get new technologies, new ways of life, new regulation and new government policies. "
     "We use ideas from economics, control theory, behavioral science and history.", ""),
]
def tagcls(s):
    return {"Active": "tag", "Starting 2027": "tag soft", "In development": "tag soft"}.get(s, "tag dim")
from figures import FIGS, CSS as FIG_CSS
assert len(FIGS) == len(projects)
proj_html = '<div class="projects">' + "".join(
    f'<article class="card proj"><div class="figbox">{fig()}</div><div class="ptext"><span class="{tagcls(s)}">{e(s)}</span> <span class="tag dim">{e(a)}</span><h3>{e(t)}</h3><p>{e(d)}</p>'
    + (f'<p class="muted">{e(n)}</p>' if n else "") + "</div></article>" for (t, s, a, d, n), fig in zip(projects, FIGS)) + "</div>"

# Only work published or presented since the lab was founded on September 1, 2026.
# Earlier work is on Prof. Sreehari's own research page.
LAB_PUBS = [
    ("2026", "Reasoning-forward models: shrinking the data center footprint of super intelligence by separating reasoning from memorized knowledge", "S. Sreehari", "AGU Fall Meeting, poster U23B-2867", ""),
]
def pubs(items):
    out = []
    for y, t, a, v, link in items:
        tl = f'<a href="{link}">{e(t)}</a>' if link else e(t)
        out.append(f'<div class="pub"><span class="year">{y}</span><span class="t">{tl}</span>'
                   + (f'<div>{e(a)}</div>' if a else "") + f'<div class="v">{e(v)}</div></div>')
    return "".join(out)

research = hero("Research", "Projects and publications",
                "We work on small reasoning models, AI agents, ocean health, imaging, cancer treatment "
                "and the economics of generative AI.")
research += band("<h2>Projects</h2><p>If you would like to know more about a project, please write to us.</p>" + proj_html)
research += band('<h2>Foundations</h2>'
                 '<p>Much of our imaging work builds on Plug-and-Play (PnP) Priors, which Prof. Sreehari developed during his PhD at Purdue. '
                 'To reconstruct an image from few measurements, we need to know something about what the image should look like. With PnP, we use a denoiser for this. We can then choose the best denoiser we have, and we do not need to change our model of the physics. '
                 'PnP is used in more than 100 research labs and in Samsung Galaxy fingerprint sensors. '
                 'Prof. Sreehari later worked with colleagues on Consensus Equilibrium, in which we combine several models and look for an answer on which they all agree.</p>'
                 '<p>This work received the IEEE Signal Processing Society Young Author Best Paper Award (2018) and the SIAM Imaging Sciences Best Paper Prize (2020). '
                 'It has been applied to electron microscopy, MRI reconstruction and biometric sensing.</p>', alt=True)
research += band("<h2>Topics for collaboration</h2>" + TOPICS_NOTE + topics_html(), id="collaborate")
research += band('<h2>Publications</h2>'
                 '<p>This list contains only publications from September 1, 2026, when the lab was founded. '
                 f'For a list of Prof. Sreehari’s publications, visit <a href="{PI_SITE}/research/#publications">his research page</a>.</p>'
                 + pubs(LAB_PUBS), alt=True, id="publications")

# ---------------------------------------------------------------- Members
pi_links = [("Personal site", PI_SITE), ("Google Scholar", "https://scholar.google.com/citations?view_op=search_authors&mauthors=Suhas+Sreehari"),
            ("GitHub", "https://github.com/ssreehari"), ("LinkedIn", "https://www.linkedin.com/in/suhas-sreehari/"),
            ("ORCID", "https://orcid.org/0000-0002-7753-0160"), ("Email", f"mailto:{EMAIL}")]
collab = [
    ("Daniel Heller", "Memorial Sloan Kettering Cancer Center", "Learning across patients for cancer treatment"),
    ("Shruthi Kubatur", "UTEP Computer Science", "Atomic Agents; AI for everyone"),
    ("Andrew Nencka", "Medical College of Wisconsin", "MRI"),
    ("Hector Santos-Villalobos", "University of Tennessee, Knoxville", "Secure and fair imaging systems"),
    ("Jeff Simmons", "Air Force Research Laboratory", "Materials imaging"),
    ("Tom Talavage", "University of Cincinnati", "MRI"),
]
mentees = [
    ("Langa Lunga", "Summer intern, Oak Ridge National Laboratory, 2023", "Adversarial robustness of super-resolution algorithms"),
    ("Awroni Bhaduri", "Summer intern, Oak Ridge National Laboratory, 2022", "Measuring transform invertibility with computational metrics"),
    ("Damian Abasto", "Wells Fargo, 2020", "Machine learning model development and validation"),
    ("Biancen Xie", "Wells Fargo, 2020", "Machine learning for finance"),
    ("Marcus Paoletti", "UC Berkeley, 2020", "Computational imaging"),
    ("Maliha Hossein", "Purdue University, 2016", "Undergraduate research in image processing"),
]
members = hero("Members", "People of the CICI Lab",
               "The lab began at UTEP in 2026. We have two undergraduate researchers, and we work with collaborators at UTEP and other institutions.", stripes=False)
members += band('<div class="grid" style="grid-template-columns:minmax(0,1fr)"><div class="card person">'
                '<span class="role">Director and principal investigator</span><h2 style="margin-bottom:6px">Prof. Suhas Sreehari</h2>'
                '<p>Prof. Sreehari is an Assistant Professor of Electrical and Computer Engineering at The University of Texas at El Paso. '
                'He was previously an Assistant Professor at the Medical College of Wisconsin, in the Data Science Institute and Biomedical Engineering, '
                'and before that worked at Oak Ridge National Laboratory and on financial fraud detection at Wells Fargo. He earned his PhD at Purdue University in 2017.</p>'
                '<p>He developed the Plug-and-Play Priors framework, now used in more than 100 labs and deployed in Samsung Galaxy fingerprint sensors. '
                'His honors include the SIAM Imaging Sciences Best Paper Prize (2020) and the IEEE Signal Processing Society Young Author Best Paper Award (2018), '
                'and he was selected by the National Academy of Engineering for the 2026 China-America Frontiers of Engineering symposium. '
                'He is an IEEE Senior Member and an elected member of the IEEE technical committee on computational imaging, and he served as Chair of the IEEE East Tennessee Section from 2022 to 2023. He is also the founder and CEO of Pelagia Labs.</p>'
                '<div class="links">' + "".join(f'<a href="{u}">{n}</a>' for n, u in pi_links) + "</div></div></div>")
undergrads = [
    ("Luciano Paniagua", "Electrical engineering, minor in mathematics · joined Fall 2026",
     "Luciano Paniagua is an electrical engineering student at UTEP, with a minor in mathematics, and expects to graduate in Fall 2028. "
     "He works in UTEP's Power and Renewable Energy Systems Laboratory, where he has written four IEEE conference papers on machine learning, "
     "language models and optimization for power systems, including a locally run assistant that answers grid operators' questions from their own documents. "
     "He spent the summers of 2025 and 2026 at Lawrence Livermore National Laboratory, first building a hardware-in-the-loop test bed for power system experiments, "
     "then a simulation pipeline for studying cascading failures in transmission grids. He is president of the IEEE student branch at UTEP."),
    ("Ruth Casas", "Computer engineering · joined Fall 2026",
     "Ruth Casas is a computer engineering student at UTEP and expects to graduate in May 2028. "
     "Before coming to UTEP, she served in the U.S. Army as an information technology specialist from 2021 to 2024, "
     "keeping networks running for operations in Kuwait, Poland, Germany and at Fort Bliss, and setting up a medical records server for a field deployment in Poland. "
     "She writes software in C++ and Python, and recently built a full-stack web application for analyzing basketball lineup data. "
     "She is a member of IEEE and the Society of Hispanic Professional Engineers."),
]
members += band('<h2>Students</h2><h3 style="margin-top:8px">Undergraduate researchers</h3><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">'
                + "".join(f'<div class="card person"><span class="role">Undergraduate researcher</span><h3>{e(n)}</h3><span class="muted">{e(m)}</span><p style="margin-top:8px">{e(b)}</p></div>' for n, m, b in undergrads)
                + '</div><h3 style="margin-top:32px">PhD positions</h3><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">'
                                '<div class="card person"><span class="role">Open positions</span><h3>Two PhD positions</h3><p>We are looking for two PhD students with strong mathematics. We also take a few UTEP juniors and seniors each year through the ECE undergraduate research program. See the <a href="contact.html">contact page</a> for how to apply.</p></div>'
                '</div>', alt=True)
members += band('<h2>Collaborators</h2><p class="muted">In alphabetical order by last name.</p><div class="grid">' + "".join(
    f'<div class="card person"><h3>{e(n)}</h3><span class="muted">{e(a)}</span><span>{e(t)}</span></div>' for n, a, t in collab) + "</div>")
members += band('<h2>Past mentees</h2><p class="muted">People Prof. Sreehari mentored before the CICI Lab began.</p><ul class="clean">' + "".join(
    f'<li><b>{e(n)}</b> · <span class="muted">{e(r)}</span><br>{e(t)}</li>' for n, r, t in mentees) + "</ul>", alt=True)

# ---------------------------------------------------------------- Teaching
current = [
    ("ECE 4390 / 5390 / 6390", "Mathematics for Artificial Intelligence", "Spring 2027 · Tuesday and Thursday, 9:00 to 10:20 am · Classroom Building C304",
     "A graduate-level course open to upper-level undergraduates and graduate students, and an ECE elective. It has four computer labs, an open-notes midterm, "
     "an oral final exam with a presentation, and one field trip, and we have some classes outdoors. "
     "By the end of the course, students should be able to speak mathematics fluently.", TEACH + "math-for-ai/"),
]
past = [
    ("2020", "Learning to Teach Machines", "Wells Fargo, corporate education"),
    ("Fall 2013", "ECE 637: Digital Image Processing (graduate teaching assistant)", "Purdue University"),
    ("Spring 2013", "MA 153: Algebra (sole instructor)", "Purdue University"),
    ("Fall 2012", "MA 165: Calculus (teaching assistant)", "Purdue University"),
    ("2011", "ELEC 8550: Computer Arithmetic (graduate teaching assistant)", "University of Windsor"),
    ("2011", "Electrical engineering laboratories", "University of Windsor"),
]
teaching = hero("Teaching", "Courses",
                "Course pages and syllabi are on Prof. Sreehari's personal site.", stripes=False)
teaching += band("<h2>Current course</h2><div class=\"grid\">" + "".join(
    f'<article class="card"><span class="tag">{e(c)}</span><h3>{e(t)}</h3><p class="muted">{e(w)}</p><p>{e(d)}</p>'
    f'<p><a class="btn" href="{u}">Course page</a></p></article>' for c, t, w, d, u in current) + "</div>")
teaching += band("<h2>Earlier teaching</h2><ul class=\"clean\">" + "".join(
    f'<li><span class="year">{e(y)}</span><b>{e(t)}</b> · <span class="muted">{e(p)}</span></li>' for y, t, p in past) + "</ul>"
    f'<p style="margin-top:20px"><a href="{TEACH}">All teaching on Prof. Sreehari\'s site</a></p>', alt=True)

# ---------------------------------------------------------------- Resources
videos = [
    ("Whales and the ocean", [
        ("Can we learn to talk to sperm whales?", "David Gruber · TED2020", "The founder of Project CETI on decoding sperm whale codas with machine learning and gentle robotics.", "https://www.ted.com/talks/david_gruber_can_we_learn_to_talk_to_sperm_whales"),
        ("How AI is decoding the language of sperm whales", "Pratyusha Sharma · TEDAI San Francisco 2024", "Patterns in sperm whale codas found with machine learning.", "https://www.ted.com/talks/pratyusha_sharma_how_ai_is_decoding_the_language_of_sperm_whales"),
        ("Why you should care about whale poo", "Asha de Vos · TEDGlobal 2014", "A marine biologist explains how whale waste fertilizes the ocean and why that makes whales important to its health.", "https://www.ted.com/talks/asha_de_vos_why_you_should_care_about_whale_poo"),
        ("How does whale communication work?", "David Gruber and Shane Gero · TED-Ed", "A short animated lesson on what whales may be telling each other.", "https://www.ted.com/talks/david_gruber_and_shane_gero_how_does_whale_communication_work"),
    ]),
    ("Conservation", [
        ("My wish: protect our oceans", "Sylvia Earle · TED2009", "The oceanographer's TED Prize talk on what the ocean has lost and how protected areas can bring it back.", "https://www.ted.com/talks/sylvia_earle_my_wish_protect_our_oceans"),
        ("Let's turn the high seas into the world's largest nature reserve", "Enric Sala · TED2018", "An economic and ecological case for protecting the high seas.", "https://www.ted.com/talks/enric_sala_let_s_turn_the_high_seas_into_the_world_s_largest_nature_reserve"),
    ]),
    ("Risks and responsibilities of AI", [
        ("The catastrophic risks of AI, and a safer path", "Yoshua Bengio · TED2025", "One of the founders of deep learning explains why agentic AI worries him and describes a safer direction.", "https://www.ted.com/talks/yoshua_bengio_the_catastrophic_risks_of_ai_and_a_safer_path"),
        ("3 principles for creating safer AI", "Stuart Russell · TED2017", "Russell explains why a machine is safer when it is not sure about what people want.", "https://www.ted.com/talks/stuart_russell_3_principles_for_creating_safer_ai"),
        ("AI is dangerous, but not for the reasons you think", "Sasha Luccioni · TEDWomen 2023", "The present-day costs of AI, including carbon emissions, energy use, copyright and bias.", "https://www.ted.com/talks/119420"),
        ("How I'm fighting bias in algorithms", "Joy Buolamwini · TEDxBeaconStreet 2016", "Buolamwini found that a face detector could not see her face, and she went on to start the Algorithmic Justice League.", "https://www.ted.com/talks/joy_buolamwini_how_i_m_fighting_bias_in_algorithms"),
    ]),
]
learning = [
    ("Linear algebra", [
        ("Essence of Linear Algebra", "Grant Sanderson (3Blue1Brown) · video series", "Short animated videos on matrices, determinants and eigenvectors. Watch these before you take a course.", "https://www.3blue1brown.com/topics/linear-algebra"),
        ("18.06 Linear Algebra", "Gilbert Strang · MIT OpenCourseWare", "The classic full course, with lectures and problem sets.", "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"),
    ]),
    ("Probability and statistics", [
        ("Statistics 110: Probability", "Joe Blitzstein · Harvard", "Lectures, handouts, practice problems and a free online edition of the textbook by Blitzstein and Hwang.", "https://stat110.hsites.harvard.edu/"),
        ("An Introduction to Statistical Learning", "James, Witten, Hastie, Tibshirani · free book", "A clear introduction to statistical learning, with labs in R and Python.", "https://www.statlearning.com/"),
    ]),
    ("Optimization", [
        ("EE364A: Convex Optimization I", "Stephen Boyd · Stanford lecture videos", "All 19 lectures of Boyd's Stanford course, with slides and notes. Watch them alongside the book.", "https://see.stanford.edu/Course/EE364A"),
        ("Convex Optimization", "Stephen Boyd and Lieven Vandenberghe · free book", "The standard reference for convex problems and how to solve them.", "https://web.stanford.edu/~boyd/cvxbook/"),
    ]),
    ("Signals and systems", [
        ("Signals and Systems (RES.6-007)", "Alan V. Oppenheim · MIT OpenCourseWare", "Video lectures on the foundations of signal processing.", "https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/"),
    ]),
    ("Machine learning", [
        ("Mathematics for Machine Learning", "Deisenroth, Faisal, Ong · free book", "The linear algebra, calculus and probability you need for machine learning, in one book.", "https://mml-book.github.io/"),
        ("Deep Learning: Foundations and Concepts", "Chris Bishop and Hugh Bishop · book, free to read online", "A modern textbook on deep learning.", "https://www.bishopbook.com/"),
        ("Neural Networks: Zero to Hero", "Andrej Karpathy · video course", "Build neural networks and a small language model from scratch, in code.", "https://karpathy.ai/zero-to-hero.html"),
        ("Practical Deep Learning for Coders", "fast.ai · free course", "A practical course in which you train a model in the first lesson.", "https://course.fast.ai/"),
    ]),
    ("Information theory", [
        ("Information Theory, Inference, and Learning Algorithms", "David MacKay · free book", "Information theory and Bayesian inference in one book.", "https://www.inference.org.uk/itila/book.html"),
    ]),
    ("Computational imaging", [
        ("Foundations of Computational Imaging", "Charles A. Bouman · course page with video lectures", "Model-based image reconstruction, including Plug-and-Play methods. The textbook is published by SIAM.", "https://charlesbouman.org/ece60141/"),
    ]),
]
def res_groups(groups):
    out = ""
    for g, items in groups:
        out += f'<h3 style="margin-top:30px">{e(g)}</h3><div class="grid">' + "".join(
            f'<div class="card res"><a class="t" href="{u}">{e(t)}</a><span class="meta">{e(m)}</span><span>{e(d)}</span></div>' for t, m, d, u in items) + "</div>"
    return out
# ---------------------------------------------------------------- Software
COURSE = TEACH + "math-for-ai/"
COLAB = "https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/"
SOFTWARE = [  # group, note, [(name, status, description, [(link text, address)])]
    ("Writing and presenting", "", [
        ("CICI Slides", "Version 2.2",
         "A LaTeX theme for research talks, lectures and handouts. We can explain the parts of an equation, build up a slide one click at a time, "
         "and make a talk and its handout from the same file. It is built on Beamer.",
         [("Download (.zip)", PI_SITE + "/assets/resources/cici-slides-v2.2.zip"), ("User manual (PDF)", PI_SITE + "/assets/resources/cici-slides-manual.pdf"), ("Sample slides (PDF)", PI_SITE + "/assets/resources/demo.pdf"), ("About the theme", PI_SITE + "/resources/")]),
        ("CICI Slides app", "In development",
         "A desktop app for people who would rather edit slides by pointing and typing. Each slide appears as LaTeX typesets it, "
         "and every change is saved in the LaTeX file. We have run it on Linux, and we have not tested it on Mac or Windows yet.", []),
    ]),
    ("Teaching", "We wrote these for Mathematics for Artificial Intelligence. Anyone may use them to learn.", [
        ("Shuttle launch lab", "Lab 1 of 4",
         "A Python notebook in which we find the exhaust velocity of the space shuttle’s engines from NASA data, and use it to help a small neural network "
         "work out whether an engine or its sensors have failed. It includes simulated flights and a neural network written in NumPy.",
         [("Open in Colab", COLAB + "lab-1/lab-1.ipynb"), ("Code (.zip)", COURSE + "files/lab-1/lab-1-code.zip"), ("Manual (PDF)", COURSE + "files/lab-1/lab-1-manual.pdf")]),
        ("Python practice notebook", "Available",
         "The examples from our Python primer for beginners, with practice problems and ten broken programs to fix.",
         [("Open in Colab", COLAB + "primers/python-primer.ipynb"), ("Primers", COURSE + "#primers")]),
    ]),
]
def soft_card(name, status, desc, links):
    cls = "tag soft" if status == "In development" else "tag"
    btns = "".join(f'<a class="btn ghost" href="{u}">{e(t)}</a>' for t, u in links)
    return (f'<div class="card soft"><div><span class="{cls}">{e(status)}</span></div><h3>{e(name)}</h3><p>{e(desc)}</p>'
            + (f'<div class="soft-links">{btns}</div>' if btns else "") + "</div>")
PRIMERS = ("Mathematics, Python and LaTeX", [
    ("Why study mathematics in the age of AI", "Suhas Sreehari · one page", "Four reasons to learn mathematics yourself, with an example from our first computer lab.", COURSE + "files/why-study-mathematics.pdf"),
    ("Python for beginners", "Suhas Sreehari · 40 pages, with a cheat sheet", "From a first line of code to matrices, data files and plots, with ten bugs to find.", COURSE + "files/primers/python-primer.pdf"),
    ("LaTeX for beginners", "Suhas Sreehari · 25 pages, with a cheat sheet", "Reports with equations, tables and figures, and slides with CICI Slides.", COURSE + "files/primers/latex-primer.pdf"),
    ("CICI Lab Technical Writing Framework", "Suhas Sreehari · 11 pages", "The guide we use when we write papers, proposals and theses, with a checklist.", COURSE + "files/final-project/cici-lab-writing-framework.pdf"),
])
resources = hero("Resources", "Software, learning and inspiration",
                 "Software we have made, books and courses we recommend, and talks that inspire us.", stripes=False)
resources += band('<p class="jumps"><a class="btn ghost" href="#software">Software</a> <a class="btn ghost" href="#learning">Learning</a> <a class="btn ghost" href="#inspiration">Inspiration</a></p>'
                  '<h2 id="software">Software</h2><p>We made these for our own work and teaching. You are welcome to use them.</p>'
                  + "".join(f'<h3 style="margin-top:30px">{e(g)}</h3><div class="grid two">' + "".join(soft_card(*it) for it in items) + "</div>" for g, note, items in SOFTWARE)
                  + '<h3 style="margin-top:30px">Research code</h3><p>We will list the code from our <a href="research.html">research projects</a> here as we release it. '
                  f'If you would like to ask about the code for a project, please write to Prof. Sreehari at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')
resources += band("<p>Most of these are free. In each group, we suggest starting with the first item.</p>".join(["<h2>Learning</h2>", ""]) + res_groups([PRIMERS] + learning), alt=True, id="learning")
resources += band("<h2>Inspiration</h2><p>These are talks we like on whales, the ocean, and the future of AI.</p>" + res_groups(videos), id="inspiration")

# ---------------------------------------------------------------- Contact
contact = hero("Contact", "Get in touch",
               "Write to Prof. Sreehari about collaboration, joining the lab or the courses.", stripes=False)
contact += band('<div class="grid">'
                f'<div class="card"><h3>Prof. Suhas Sreehari</h3><p class="contact-line"><a href="mailto:{EMAIL}">{EMAIL}</a></p>'
                '<p class="contact-line">+1 865-985-1885</p>'
                '<p>Office E315, Engineering Building<br>The University of Texas at El Paso<br>500 W University Ave, El Paso, TX 79968</p>'
                '<p class="muted">Office hours by appointment. Spring 2027 hours will be posted here.</p></div>'
                '<div class="card"><h3>Prospective students</h3>'
                '<p>We have two open PhD positions. Please email your CV, transcript, a one-page research statement, and any papers or code you have written. '
                'Read the <a href="research.html">research page</a> first and tell us which project interests you and why. PhD applicants should also apply through the <a href="https://www.utep.edu/graduate/apply-now/apply-now.html">UTEP Graduate School application page</a>.</p>'
                '<p><a class="btn" href="apply.html">How to apply</a></p>'
                '<p>UTEP juniors and seniors can join through the ECE undergraduate research program. Email with your transcript and a few lines on what you want to learn.</p></div>'
                "</div>")
contact += band("<h2>Topics for collaboration</h2>" + TOPICS_NOTE + topics_html(), alt=True, id="collaborate")

apply = hero("Join the lab", "How to apply",
             "Please read this page before you write to us. You will find out how we work, why we do this work, "
             "and what we look for in your statement and your letters of reference.")
apply += band("<h2>How we work</h2>"
              "<p>We start from problems that matter to people and to the planet, and we work back to the mathematics and computing they need. "
              "Good research often begins with a question you keep thinking about. We look for students who notice when a result looks odd "
              "and want to find out why.</p>"
              "<p>At the start, we usually do not know how to solve the problem. You will try ideas that fail, and that is part of the work. "
              "If you tried something carefully and it did not work, we want to hear about that too. "
              "We also like working with students who help their labmates, because nobody can solve these problems alone.</p>")
apply += band("<h2>Why we do this work</h2>"
              "<p>AI and computing now affect how people receive medical care, how ships cross the ocean, and who can afford the newest tools. "
              "We want these tools to cost little to run, to use less energy and water, and to reach people who are often left out, "
              "such as small clinics, field stations and people whose only computer is a phone.</p>"
              "<p>We want a future in which everyone shares the benefits of this technology and the planet stays healthy. "
              "If you want to work toward that future, we would like to hear from you.</p>", alt=True)
tips = [
    "Begin with one problem you care about, and tell us why you care about it.",
    "Describe something you built, proved or measured. Tell us what you learned from it, including what went wrong.",
    "If you worked with other people, tell us which parts you did yourself.",
    "Read our research page, and tell us which project interests you most and why.",
    "If you have not published a paper yet, that is fine. Tell us what you have built or tried.",
    "Keep the statement to one page, and use plain words and short sentences.",
    "Write it yourself. You may use a tool to check grammar, but the ideas and the words should be yours.",
]
apply += band("<h2>Writing your statement</h2>"
              "<p>Your statement is the best way for us to get to know you before we meet. Please be <mark>specific and honest</mark>.</p>"
              "<ul class=\"plain\">" + "".join(f"<li>{e(t)}</li>" for t in tips) + "</ul>")
letters = [
    "How you approach a problem you have not seen before, with a specific example.",
    "Your ability in mathematics, and how clearly you write and explain your work.",
    "How you respond when an idea fails, and whether you keep going and try another way.",
    "How you work with other people, and whether you help the people around you.",
    "How the writer knows you, for how long, and how you compare with other students they have taught or supervised.",
]
apply += band("<h2>Letters of reference for the PhD</h2>"
              "<p>PhD applicants need <mark>three letters of reference</mark>. Each letter should come from someone who knows your work closely, "
              "such as a research supervisor, a professor whose course you took, or a manager at work. "
              "Ask your writers to give specific examples. We find these more useful than general praise.</p>"
              "<p>Together, the three letters should tell us about:</p>"
              "<ul class=\"plain\">" + "".join(f"<li>{e(t)}</li>" for t in letters) + "</ul>"
              "<p>We learn more from a detailed letter by someone who supervised your project than from a short letter by someone famous.</p>", alt=True)
apply += band("<h2>Applying</h2>"
              "<ol class=\"plain\">"
              f"<li>Email Prof. Sreehari at <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with your CV, transcript, one-page statement, and any papers or code you have written. "
              "Tell us which project interests you.</li>"
              "<li>Apply to the PhD program in Electrical and Computer Engineering through the UTEP Graduate School, and mention Prof. Sreehari in your application.</li>"
              "</ol>"
              f"<p><a class=\"btn\" href=\"https://www.utep.edu/graduate/apply-now/apply-now.html\">UTEP Graduate School application</a> <a class=\"btn ghost\" href=\"contact.html\">Contact the lab</a></p>"
              "<p class=\"muted\">UTEP juniors and seniors can join the lab through the ECE undergraduate research program. "
              "Email us your transcript and a few lines on what you want to learn.</p>")

CONTENT = {
    "index.html": ("About", "The CICI Lab (Computational Intelligence for Collective Impact) at UTEP Electrical and Computer Engineering, directed by Prof. Suhas Sreehari.", about),
    "research.html": ("Research", "Projects, publications and collaboration topics of the CICI Lab at UTEP.", research),
    "members.html": ("Members", "The director, students and collaborators of the CICI Lab at UTEP.", members),
    "teaching.html": ("Teaching", "Courses taught by Prof. Suhas Sreehari, with links to course pages.", teaching),
    "resources.html": ("Resources", "Software from the CICI Lab, books and courses we recommend, and talks that inspire us.", resources),
    "contact.html": ("Contact", "How to reach the CICI Lab, apply, or propose a collaboration.", contact),
    "apply.html": ("How to apply", "How to apply to the CICI Lab at UTEP: how we work, why we do this work, how to write a strong statement, and what PhD reference letters should cover.", apply),
}
for f, (t, d, b) in CONTENT.items():
    (ROOT / f).write_text(page(f, t, d, b))
(ROOT / "software.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Software | CICI Lab</title>'
    '<meta http-equiv="refresh" content="0; url=resources.html#software"></head><body><p>Our software is now on the <a href="resources.html#software">Resources page</a>.</p></body></html>\n')
print("built", len(CONTENT), "pages")
