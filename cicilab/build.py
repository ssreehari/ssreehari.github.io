"""Builds the CICI Lab site. Edit the content below, then run: python3 build.py"""
import html, pathlib, re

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

STRIPES = '''<div class="stripes" aria-hidden="true" style="position:absolute;top:0;right:0;bottom:0;width:min(46%,560px);overflow:hidden"><svg viewBox="0 0 700 900" preserveAspectRatio="xMaxYMin slice" width="100%" height="100%" style="fill:var(--accent2)"><path d="M76 -11l25 -25 -93 -93 -142 142 25 25 117 -117zM76 187l25 -25 -93 -93 -142 142 25 25 117 -117zM8 465l-142 142 25 25 117 -117 68 68 25 -25zM8 663l-142 142 25 25 117 -117 68 68 25 -25zM8 861l-142 142 25 25 117 -117 68 68 25 -25zM274 -11l25 -25 -93 -93 -142 142 25 25 117 -117zM8 -30l-93 93 25 25 68 -68 117 117 25 -25zM274 187l25 -25 -93 -93 -142 142 25 25 117 -117zM206 168l-93 93 25 25 68 -68 117 117 25 -25zM8 168l-93 93 25 25 68 -68 117 117 25 -25zM8 267l-142 142 25 25 117 -117 68 68 25 -25zM206 267l-142 142 25 25 117 -117 68 68 25 -25zM138 484l68 -68 117 117 25 -25 -142 -142 -93 93zM8 366l-93 93 25 25 68 -68 117 117 25 -25zM206 465l-142 142 25 25 117 -117 68 68 25 -25zM138 682l68 -68 117 117 25 -25 -142 -142 -93 93zM8 564l-93 93 25 25 68 -68 117 117 25 -25zM206 663l-142 142 25 25 117 -117 68 68 25 -25zM206 762l-93 93 25 25 68 -68 117 117 25 -25zM8 762l-93 93 25 25 68 -68 117 117 25 -25zM206 861l-142 142 25 25 117 -117 68 68 25 -25zM404 -129l-142 142 25 25 117 -117 68 68 25 -25zM206 -30l-93 93 25 25 68 -68 117 117 25 -25zM404 -30l-93 93 25 25 68 -68 117 117 25 -25zM262 211l25 25 117 -117 68 68 25 -25 -93 -93zM336 286l68 -68 117 117 25 -25 -142 -142 -93 93zM472 385l25 -25 -93 -93 -142 142 25 25 117 -117zM404 366l-93 93 25 25 68 -68 117 117 25 -25zM472 583l25 -25 -93 -93 -142 142 25 25 117 -117zM404 564l-93 93 25 25 68 -68 117 117 25 -25zM472 781l25 -25 -93 -93 -142 142 25 25 117 -117zM404 762l-93 93 25 25 68 -68 117 117 25 -25zM472 979l25 -25 -93 -93 -142 142 25 25 117 -117zM460 13l25 25 117 -117 68 68 25 -25 -93 -93zM602 -30l-93 93 25 25 68 -68 117 117 25 -25zM602 69l-142 142 25 25 117 -117 68 68 25 -25zM602 168l-93 93 25 25 68 -68 117 117 25 -25zM602 267l-142 142 25 25 117 -117 68 68 25 -25zM602 366l-93 93 25 25 68 -68 117 117 25 -25zM602 465l-142 142 25 25 117 -117 68 68 25 -25zM602 564l-93 93 25 25 68 -68 117 117 25 -25zM602 663l-142 142 25 25 117 -117 68 68 25 -25zM602 762l-93 93 25 25 68 -68 117 117 25 -25zM460 1003l25 25 117 -117 68 68 25 -25 -93 -93zM683 38l117 -117 149 149 0 -51 -149 -148 -142 142zM800 69l-142 142 25 25 117 -117 149 149 0 -51zM800 267l-142 142 25 25 117 -117 149 149 0 -51zM800 465l-142 142 25 25 117 -117 149 149 0 -51zM800 663l-142 142 25 25 117 -117 149 149 0 -51zM800 861l-142 142 25 25 117 -117 149 149 0 -51z"/></svg></div>'''

def page(fname, title, desc, body, parent=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f in (fname, parent) else ""}>{n}</a>' for f, n in PAGES)
    full = "CICI Lab" if fname == "index.html" else f"{title} · CICI Lab"
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="claude:search" content="The CICI Lab website: a research group page with about, research, members, teaching, resources and contact pages, in white or charcoal with deep purple and pale purple. Visitors read about projects, publications and courses, and find talks and learning material.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="assets/cici-logo-charcoal.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,500;0,600;1,500&family=Montserrat:ital,wght@0,200;0,600;0,700;0,800;0,900;1,800&display=swap" rel="stylesheet">
<script src="../assets/js/daylight.js?v={VER}"></script>
<link rel="stylesheet" href="assets/style.css?v={VER}">
</head>
<body>
<div class="paperbar" role="region" aria-label="Print version">
<span>This is the print version, on a white background.</span>
<button class="btn" id="paper-print" type="button">Print</button>
<button class="btn ghost" id="paper-back" type="button">Back to the screen version</button>
</div>
<header class="top"><div class="top-bars" aria-hidden="true"><svg viewBox="0 0 700 900" preserveAspectRatio="xMaxYMin slice" width="100%" height="100%" style="fill:var(--accent2)"><path d="M76 -11l25 -25 -93 -93 -142 142 25 25 117 -117zM76 187l25 -25 -93 -93 -142 142 25 25 117 -117zM8 465l-142 142 25 25 117 -117 68 68 25 -25zM8 663l-142 142 25 25 117 -117 68 68 25 -25zM8 861l-142 142 25 25 117 -117 68 68 25 -25zM274 -11l25 -25 -93 -93 -142 142 25 25 117 -117zM8 -30l-93 93 25 25 68 -68 117 117 25 -25zM274 187l25 -25 -93 -93 -142 142 25 25 117 -117zM206 168l-93 93 25 25 68 -68 117 117 25 -25zM8 168l-93 93 25 25 68 -68 117 117 25 -25zM8 267l-142 142 25 25 117 -117 68 68 25 -25zM206 267l-142 142 25 25 117 -117 68 68 25 -25zM138 484l68 -68 117 117 25 -25 -142 -142 -93 93zM8 366l-93 93 25 25 68 -68 117 117 25 -25zM206 465l-142 142 25 25 117 -117 68 68 25 -25zM138 682l68 -68 117 117 25 -25 -142 -142 -93 93zM8 564l-93 93 25 25 68 -68 117 117 25 -25zM206 663l-142 142 25 25 117 -117 68 68 25 -25zM206 762l-93 93 25 25 68 -68 117 117 25 -25zM8 762l-93 93 25 25 68 -68 117 117 25 -25zM206 861l-142 142 25 25 117 -117 68 68 25 -25zM404 -129l-142 142 25 25 117 -117 68 68 25 -25zM206 -30l-93 93 25 25 68 -68 117 117 25 -25zM404 -30l-93 93 25 25 68 -68 117 117 25 -25zM262 211l25 25 117 -117 68 68 25 -25 -93 -93zM336 286l68 -68 117 117 25 -25 -142 -142 -93 93zM472 385l25 -25 -93 -93 -142 142 25 25 117 -117zM404 366l-93 93 25 25 68 -68 117 117 25 -25zM472 583l25 -25 -93 -93 -142 142 25 25 117 -117zM404 564l-93 93 25 25 68 -68 117 117 25 -25zM472 781l25 -25 -93 -93 -142 142 25 25 117 -117zM404 762l-93 93 25 25 68 -68 117 117 25 -25zM472 979l25 -25 -93 -93 -142 142 25 25 117 -117zM460 13l25 25 117 -117 68 68 25 -25 -93 -93zM602 -30l-93 93 25 25 68 -68 117 117 25 -25zM602 69l-142 142 25 25 117 -117 68 68 25 -25zM602 168l-93 93 25 25 68 -68 117 117 25 -25zM602 267l-142 142 25 25 117 -117 68 68 25 -25zM602 366l-93 93 25 25 68 -68 117 117 25 -25zM602 465l-142 142 25 25 117 -117 68 68 25 -25zM602 564l-93 93 25 25 68 -68 117 117 25 -25zM602 663l-142 142 25 25 117 -117 68 68 25 -25zM602 762l-93 93 25 25 68 -68 117 117 25 -25zM460 1003l25 25 117 -117 68 68 25 -25 -93 -93zM683 38l117 -117 149 149 0 -51 -149 -148 -142 142zM800 69l-142 142 25 25 117 -117 149 149 0 -51zM800 267l-142 142 25 25 117 -117 149 149 0 -51zM800 465l-142 142 25 25 117 -117 149 149 0 -51zM800 663l-142 142 25 25 117 -117 149 149 0 -51zM800 861l-142 142 25 25 117 -117 149 149 0 -51z"/></svg></div><div class="wrap">
<a class="brand" href="index.html" aria-label="CICI Lab, Computational Intelligence for Collective Impact, home">{LOGO}</a>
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

# ---------------------------------------------------------------- pages that both sites show
# Research and Resources are written once, in this file. Each one is a list of parts: (id, title, content).
# Both sites get exactly the same page between the header and the footer. Only the addresses of the links differ:
# {lab} is "" on the lab site and "/cicilab/" on Prof. Sreehari's site.
def shared_page(name, title, lead, parts, end=""):
    links = " ".join(f'<a class="btn ghost" href="#{i}">{e(t)}</a>' for i, t, _ in parts)
    out = hero("", title, f'{lead}</p><p class="jumps">{links}').replace('<p class="kicker"></p>\n', "")
    out += "".join(band(f"<h2>{e(t)}</h2>{c}", alt=bool(n % 2), id=i) for n, (i, t, c) in enumerate(parts))
    if end:                    # a section at the bottom that visitors open themselves
        out += band(end, alt=bool(len(parts) % 2), id="talks")
    if (ROOT.parent / "_config.yml").exists():          # the lab folder on its own has no personal site next to it
        (ROOT.parent / f"{name}.html").write_text(
            f"---\nlayout: default\ntitle: {title}\npermalink: /{name}/\nshared: true\n---\n"
            "{% comment %} Written by cicilab/build.py. Edit the content there. {% endcomment %}\n" + out.replace("{lab}", "/cicilab/") + "\n")
    return out.replace("{lab}", "")


AREAS = "multimodal learning and inference, optimization, machine learning, small language and reasoning models, and computational imaging"

# Posters (PDF) are kept on the personal site
AGU_POSTER = "https://ssreehari.github.io/assets/posters/agu-2026-reasoning-forward-models.pdf"
NAE_POSTER = "https://ssreehari.github.io/assets/posters/nae-2026-medical-imaging.pdf"

# ---------------------------------------------------------------- shared content
TOPICS = [
    ("Small reasoning models on everyday devices", "We want models that can reason well without memorizing much, and that are small enough for a phone or a laptop."),
    ("Learning without sharing data", "We work on separable and federated learning for places that cannot share their data, such as hospitals and field stations."),
    ("Multimodal sensing for ocean health", "We want to combine satellite images, whale tags, underwater recordings, and weather data to study whales and the health of the ocean."),
    ("Computational imaging and inverse problems", "We reconstruct images in MRI and microscopy, often with Plug-and-Play Priors or Consensus Equilibrium."),
    ("Learning across patients to adapt cancer treatment", "We use the treatment records of many patients to suggest the next step for one patient."),
    ("Reliable agents built from small, tested parts", "We build AI agents from small parts that we can test one at a time and use again."),
    ("The energy and water cost of AI", "We measure how much energy and water we use when we run large models, and we look for ways to solve the same problems with much less."),
    ("Economics after generative AI", "We study how the economy may settle after new technologies, new regulation, and new ways of life."),
]
def topics_html():
    return '<ul class="topics">' + "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in TOPICS) + "</ul>"

TOPICS_NOTE = (f'<p>If one of these is close to your work, please write to Prof. Sreehari at '
               f'<a href="mailto:{EMAIL}">{EMAIL}</a> with a few lines about your problem and your data. '
               'We are glad to hear from academic groups, agencies, clinicians, conservation organizations, and companies.</p>')

# ---------------------------------------------------------------- About
pillars = [
    ("Sustainable and responsible AI", "We build small models in which we keep reasoning apart from memorized facts. We can run them on phones and laptops, with far less power and water than we need for the models in data centers."),
    ("Planetary health", "We are starting a research program on the ocean. We will use satellite images, whale tags, and underwater sound to study where whales go, and how their behavior changes because of what people do."),
    ("Human technology", "We make images from incomplete measurements, for example in MRI. We also study how doctors can use the treatment records of many patients to care for a new one."),
]
news = [
    ("Dec 2026", f'Prof. Sreehari presented the poster <a href="{AGU_POSTER}">“Reasoning-Forward Models: Shrinking the Data Center Footprint of Super Intelligence by Separating Reasoning from Memorized Knowledge”</a> at the AGU Fall Meeting in San Francisco.'),
    ("2026", f'Prof. Sreehari was selected by the National Academy of Engineering for the China-America Frontiers of Engineering symposium in Hong Kong. He presented the poster <a href="{NAE_POSTER}">“Medical Imaging: Are We Actually Leaving Something on the Table?”</a>'),
    ("Spring 2027", f'Prof. Sreehari teaches <a href="{TEACH}math-for-ai/">Mathematics for Artificial Intelligence</a> (ECE 4390/5390/6390) at UTEP.'),
    ("Jan 2025", "Prof. Sreehari was elected to the IEEE technical committee on computational imaging."),
]
about = hero(
    "The University of Texas at El Paso · Electrical and Computer Engineering",
    "Computational Intelligence for <em>Collective</em> Impact",
    "At the CICI Lab, we develop computational methods for sustainable and responsible AI, for planetary health, "
    "and for human technology such as imaging and medicine. "
    "Our work ranges from small language models that run on everyday devices to multi-modal sensor fusion algorithms "
    "and inference for ocean and marine life health monitoring, cancer treatment, and the economics of generative AI.")
about += band('<h2>Three areas of work</h2><div class="grid">' + "".join(
    f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in pillars) + "</div>")
questions = [
    ("Combining imperfect evidence",
     "We often have many sources of evidence, such as satellite images, animal tags, and patient records, and none of them is very good alone. We study how to combine them, when we do better with all of them than with one good source, and how far we can trust the result. We also want to do this without moving all the data to one place."),
    ("Separating reasoning from knowledge",
     "People can reason well about a subject and look up the facts they have forgotten. We want to build small models that work in the same way."),
    ("Training small language models",
     "We study how to train language models that are small enough for a phone or a laptop and can still solve hard problems. We need much less energy and water to run them."),
    ("The economy after generative AI",
     "We study how the economy may settle after generative AI, and how this depends on new technologies, new ways of working, regulation, and government action."),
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
     "We train a small model to reason in each field, such as physics, mathematics, biology, or economics. When we get a question, we turn it into a graph with a small language model, "
     "and we choose the right expert for it. We look up facts only when we need them. If a model does not know the answer, we want it to say so. "
     "We hope to show that we can solve most reasoning problems with models small enough for a phone.",
     f'First presented at the AGU Fall Meeting, December 2026. <a href="{AGU_POSTER}">See the poster (PDF)</a>.'),
    ("AI for Everyone", "Active", "Sustainable AI",
     "Hospitals, field stations, and companies often cannot share their data. We want to help them learn from each other anyway. In separable learning, the data stays at each site, and we share only the trained models. "
     "We also work on federated learning with differential privacy. Our main question is how to combine the small models from different sites into one model that works for everyone.", ""),
    ("Multimodal fusion for ocean health", "Starting 2027", "Planetary health",
     "We are starting a research program on the ocean. We will combine satellite images, whale tags, underwater recordings, and weather data to map where whales are and how they migrate. "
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
     "We study how the economy may settle after generative AI, as we get new technologies, new ways of life, new regulation, and new government policies. "
     "We use ideas from economics, control theory, behavioral science, and history.", ""),
]
def tagcls(s):
    return {"Active": "tag", "Starting 2027": "tag soft", "In development": "tag soft"}.get(s, "tag dim")
from figures import FIGS, CSS as FIG_CSS
assert len(FIGS) == len(projects)
proj_html = '<div class="projects">' + "".join(
    f'<article class="card proj"><div class="figbox">{fig()}</div><div class="ptext"><span class="{tagcls(s)}">{e(s)}</span> <span class="tag dim">{e(a)}</span><h3>{e(t)}</h3><p>{e(d)}</p>'
    + (f'<p class="muted">{n}</p>' if n else "") + "</div></article>" for (t, s, a, d, n), fig in zip(projects, FIGS)) + "</div>"

# Only work published or presented since the lab was founded on September 1, 2026.
# Earlier work is on Prof. Sreehari's own research page.
LAB_PUBS = [
    ("2026", "Reasoning-forward models: shrinking the data center footprint of super intelligence by separating reasoning from memorized knowledge", "S. Sreehari", "AGU Fall Meeting, poster U23B-2867", AGU_POSTER),
]
def pubs(items):
    out = []
    for y, t, a, v, link in items:
        tl = f'<a href="{link}">{e(t)}</a>' if link else e(t)
        out.append(f'<div class="pub"><span class="year">{y}</span><span class="t">{tl}</span>'
                   + (f'<div>{e(a)}</div>' if a else "") + f'<div class="v">{e(v)}</div></div>')
    return "".join(out)

# Work from before the lab began: title, text, papers (key on Prof. Sreehari's list of publications, year). 
PUBS_PAGE = PI_SITE + "/research/publications/"
PAST = [
    ("Plug-and-Play (PnP) Priors",
     "To reconstruct an image from few measurements, we need to know something about what the image should look like. For many of the best denoisers, nobody has written this down as a probability model. "
     "With PnP, we use the denoiser itself. Prof. Sreehari co-developed PnP during his PhD at Purdue. It is used in more than 100 research labs and in the fingerprint sensors of Samsung Galaxy phones. "
     "This work received the SIAM Imaging Sciences Best Paper Prize (2020) and the IEEE Signal Processing Society Young Author Best Paper Award (2018).",
     [("sreehari2016plug", "2016"), ("sreehari2017multi", "2017")]),
    ("Consensus Equilibrium (CE)",
     "Sometimes we have several models, and each of them is good at one part of a problem. With CE, we look for the answer on which they all agree, and we do not need to write down a single cost function. "
     "The National Science Foundation funded further work on this idea with a $1.2M grant.",
     [("buzzard2018plug", "2018")]),
    ("Privacy-preserving imaging",
     "We turn a face into a different image, such as a landscape, with generative networks. We can then check who a person is without showing their face. We also measured how hard it is to get the face back.",
     [("sreehari2023bias", "2023"), ("bhaduri2023measuring", "2023")]),
    ("Geometry of neural networks",
     "When a neural network has learned a poor representation of the data, we want to know where it went wrong. We used differential geometry, and in particular the Fisher-Rao metric, to find out.",
     [("sreehari2025differential", "2025"), (NAE_POSTER, "2026")]),
    ("Fast microscopy",
     "We scanned a laser across a sample along Lissajous curves and measured only some of the pixels. We estimated the rest with a model of the image, and recorded microscope video at up to about a thousand frames per second.",
     [("sullivan2014high", "2014"), ("geiger2017sparse", "2017")]),
    ("Fast arithmetic for cryptography",
     "In public-key cryptography, we multiply very large integers and reduce them again and again. We chose numbers related to Mersenne primes, so that we could do this faster.",
     [("sreehari2012mersenne", "2012"), ("sreehari2012fast", "2012")]),
]
def past_html():
    cards = ""
    for t, d, papers in PAST:
        links = "".join(f'<a class="btn ghost" href="{k}">Poster, {y}</a>' if k.endswith(".pdf") else f'<a class="btn ghost" href="{PUBS_PAGE}#{k}">Paper, {y}</a>' for k, y in papers)
        cards += (f'<div class="card soft"><div><span class="tag dim">Past research</span></div><h3>{e(t)}</h3>'
                  f'<p>{e(d)}</p><div class="soft-links">{links}</div></div>')
    return ("<p>This is a selection of work from before the CICI Lab began in September 2026. We still use some of these methods in our current projects.</p>"
            f'<div class="grid two">{cards}</div>')

PLACES = ["Stanford University", "MIT", "Caltech", "Harvard-MIT Health Sciences & Technology", "Carnegie Mellon University",
          "Indian Institute of Science", "Los Alamos National Laboratory", "Oak Ridge National Laboratory"]
TALKS = [("Are ground-up language models relevant in the age of ChatGPT?", "Toronto ML Summit, 2023"),
         ("Plug and Play: A General Approach to AI & Sensor Model Fusion", "SIAM Prize Talk, 2020"),
         ("Advanced Bayesian Prior Models for Computational Imaging", "Los Alamos, 2018"),
         ("Distributed Optimization Methods for Scientific Imaging", "Oak Ridge, 2017")]
talks = ('<details class="fold"><summary><h2>Guest lectures and invited talks</h2></summary>'
         "<p>Prof. Sreehari has given more than 15 invited talks, at places including:</p><ul>" + "".join(f"<li>{e(x)}</li>" for x in PLACES) + "</ul>"
         "<h3>Recent topics</h3><ul>" + "".join(f"<li>“{e(t)}” ({e(w)})</li>" for t, w in TALKS) + "</ul></details>")

research = shared_page("research", "Research", f"We work on {AREAS}.", [
    ("current", "Current research", "<p>These are the projects in the CICI Lab now. If you would like to know more about one of them, please write to us.</p>" + proj_html),
    ("past", "Select past research", past_html()),
    ("publications", "Publications", "<p>This list contains only publications from September 1, 2026, when the lab was founded.</p>" + pubs(LAB_PUBS)
     + f'<p style="margin-top:24px"><a class="btn" href="{PUBS_PAGE}">All publications by Prof. Sreehari</a></p>'),
], end=talks)

# ---------------------------------------------------------------- Members
pi_links = [("Personal site", PI_SITE), ("Google Scholar", "https://scholar.google.com/citations?view_op=search_authors&mauthors=Suhas+Sreehari"),
            ("GitHub", "https://github.com/ssreehari"), ("LinkedIn", "https://www.linkedin.com/in/suhas-sreehari/"),
            ("ORCID", "https://orcid.org/0000-0002-7753-0160"), ("Email", f"mailto:{EMAIL}")]
mentees = [
    ("Langa Lunga", "Summer intern, Oak Ridge National Laboratory, 2023", "Adversarial robustness of super-resolution algorithms"),
    ("Awroni Bhaduri", "Summer intern, Oak Ridge National Laboratory, 2022", "Measuring transform invertibility with computational metrics"),
    ("Damian Abasto", "Wells Fargo, 2020", "Machine learning model development and validation"),
    ("Biancen Xie", "Wells Fargo, 2020", "Machine learning for finance"),
    ("Marcus Paoletti", "UC Berkeley, 2020", "Computational imaging"),
    ("Maliha Hossein", "Purdue University, 2016", "Undergraduate research in image processing"),
]
PEOPLE_CSS = """<style>
.people h2{margin:52px 0 22px;font-size:clamp(23px,3vw,29px)}
.people h2:first-child{margin-top:0}
.people h2+.muted{margin:-14px 0 22px}
.member{display:grid;grid-template-columns:128px minmax(0,1fr);gap:4px 24px;align-items:start;margin-bottom:26px}
.member .face{position:relative;width:128px;aspect-ratio:1;border-radius:20px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:#E4D9EF;color:#440A71;font:700 36px/1 Montserrat,Inter,sans-serif}
.member .face img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.member .who{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;min-height:36px;margin-bottom:4px}
.member h3{margin:0;font-size:20px;font-weight:600;line-height:1.25;color:var(--accent-text)}
.member h3 a{color:inherit;text-decoration:none}
.member h3 a:hover{text-decoration:underline}
.member p{margin:0}
.dots{display:flex;flex-wrap:wrap;gap:7px}
.dots a{width:34px;height:34px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:var(--accent);color:var(--accent-ink);text-decoration:none;font:700 13px/1 Montserrat,Inter,sans-serif}
.dots a:hover{background:var(--ink);color:var(--bg)}
.dots svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
@media(max-width:600px){.member{grid-template-columns:88px minmax(0,1fr);gap:4px 16px}.member .face{width:88px;border-radius:15px;font-size:25px}.dots{gap:6px}}
@media print{.member{break-inside:avoid}}
</style>
"""
ICON = {        # small drawings for the round buttons; two of them are letters
    "Personal site": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11.5 12 4l8.5 7.5M6 9.8V20h12V9.8M10 20v-5.5h4V20"/></svg>',
    "Google Scholar": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 9.5 12 5l10 4.5L12 14zM6.5 11.8V16c2.8 2.6 8.2 2.6 11 0v-4.2M22 9.5V15"/></svg>',
    "GitHub": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.6 5l-3.2 14"/></svg>',
    "LinkedIn": "in", "ORCID": "iD",
    "Email": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3.5 6.5 12 13l8.5-6.5"/></svg>',
    "How to apply": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}
def member(name, text, links=(), title="", initials=""):
    """One person. The photo is assets/people/first-last.jpg. As long as there is no photo, the page shows the initials.
    links is a list of (kind, address), and kind is one of the names in ICON."""
    slug = re.sub(r"[^a-z]+", "-", name.lower()).strip("-")
    ini = initials or "".join(w[0] for w in re.split(r"[ -]", name)[:3])
    home = dict(links).get("Personal site") or dict(links).get("How to apply")
    head = f'<a href="{home}">{e(title or name)}</a>' if home else e(title or name)
    photo = "" if initials else f'<img src="assets/people/{slug}.jpg" alt="{e(name)}" width="128" height="128" onerror="this.remove()">'
    dots = '<span class="dots">' + "".join(f'<a href="{u}" aria-label="{k}, {e(name)}" title="{k}">{ICON[k]}</a>' for k, u in links) + "</span>" if links else ""
    return f'<div class="member"><div class="face"><span aria-hidden="true">{ini}</span>{photo}</div><div><div class="who"><h3>{head}</h3>{dots}</div><p>{text}</p></div></div>'
phd = []            # add students here, in the same form as the undergraduates: (name, text, links)
undergrads = [
    ("Luciano Paniagua", "Luciano is an undergraduate student in Electrical Engineering, with a minor in mathematics. He has worked on machine learning and language models for power systems, and he joined the lab in Fall 2026.", []),
    ("Ruth Casas", "Ruth is an undergraduate student in Computer Engineering. She writes software in C++ and Python, and she joined the lab in Fall 2026.", []),
]
members = hero("Members", "People of the CICI Lab",
               "The lab began at UTEP in 2026. We have two undergraduate researchers, and we work with collaborators at UTEP and other institutions.", stripes=False)
members += band('<div class="people"><h2>Director</h2>'
    + member("Suhas Sreehari", "Prof. Sreehari is an Assistant Professor in the Department of Electrical and Computer Engineering. He works on small language and reasoning models, multimodal learning, and computational imaging. During his PhD, he co-developed the Plug-and-Play Priors framework.", pi_links, title="Prof. Suhas Sreehari")
    + "<h2>PhD Students</h2>" + "".join(member(*p) for p in phd)
    + member("Open positions", "We are looking for two PhD students with strong mathematics. Please read how to apply before you write to us.", [("How to apply", "apply.html")], title="Two open positions", initials="+2")
    + "<h2>Undergraduate Researchers</h2>" + "".join(member(*p) for p in undergrads) + "</div>")
members += band('<h2>Past mentees</h2><p class="muted">People Prof. Sreehari mentored before the CICI Lab began.</p><ul class="clean">' + "".join(
    f'<li><b>{e(n)}</b> · <span class="muted">{e(r)}</span><br>{e(t)}</li>' for n, r, t in mentees) + "</ul>", alt=True)
# A collapsed list. To add a person, add the name here.
past_collaborators = ["Charles Bouman", "Brendt Wohlberg", "Garth Simpson", "Lawrence Drummy", "Jeff Simmons"]
members += band('<details class="fold"><summary><h2>Past collaborators</h2></summary><ul class="clean">' + "".join(f"<li>{e(n)}</li>" for n in past_collaborators) + "</ul></details>", id="past-collaborators")

# ---------------------------------------------------------------- Teaching
# This page is a copy of /teaching/ on Prof. Sreehari's site. Both pages read the same text, which is in
# _includes/teaching-text.md, and the same heading, which is at the top of teaching.md. GitHub puts it in when it
# builds the site, so a change there appears on both pages, and this script does not have to be run.
teaching = """{% assign source = site.pages | where: "url", "/teaching/" | first %}{% capture text %}{% include teaching-text.md %}{% endcapture %}{% assign text = text | markdownify %}
""" + hero("KICKER", "HEADING", "LEAD").replace("KICKER", "{{ source.kicker }}").replace("HEADING", "{{ source.heading }}").replace("LEAD", "{{ source.lead }}</p>\n<p class=\"lead\">{{ source.lead2 }}") + """
{% assign chunks = text | split: "<h2" %}
{% for chunk in chunks %}{% assign t = chunk | strip %}{% if t != "" %}
<section class="band{% cycle '', ' alt' %}"><div class="wrap prose">{% unless forloop.first %}<h2{% endunless %}{{ chunk }}</div></section>
{% endif %}{% endfor %}
"""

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
        ("AI is dangerous, but not for the reasons you think", "Sasha Luccioni · TEDWomen 2023", "The present-day costs of AI, including carbon emissions, energy use, copyright, and bias.", "https://www.ted.com/talks/119420"),
        ("How I'm fighting bias in algorithms", "Joy Buolamwini · TEDxBeaconStreet 2016", "Buolamwini found that a face detector could not see her face, and she went on to start the Algorithmic Justice League.", "https://www.ted.com/talks/joy_buolamwini_how_i_m_fighting_bias_in_algorithms"),
    ]),
]
PRIMER = lambda t: f"CICI Lab Primer: {t}"
PF = "files/primers/"
learning = [
    ("Linear algebra", [
        (PRIMER("Linear algebra"), "Suhas Sreehari · 49 pages, with a cheat sheet and a glossary", "How to read a matrix as a measuring instrument, find what it cannot measure, and calculate how much it amplifies noise.", "{lab}" + PF + "linear-algebra.pdf"),
        ("Essence of Linear Algebra", "Grant Sanderson (3Blue1Brown) · video series", "Short animated videos on matrices, determinants, and eigenvectors. Watch these before you take a course.", "https://www.3blue1brown.com/topics/linear-algebra"),
        ("18.06 Linear Algebra", "Gilbert Strang · MIT OpenCourseWare", "The classic full course, with lectures and problem sets.", "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"),
    ]),
    ("Probability and statistics", [
        (PRIMER("Probability theory"), "Suhas Sreehari · 50 pages, with a cheat sheet and a glossary", "Random variables, Bayes' theorem, combining several sensors, and a short introduction to measure theory.", "{lab}" + PF + "probability-theory.pdf"),
        (PRIMER("Statistics"), "Suhas Sreehari · 50 pages, with a cheat sheet and a glossary", "How to estimate a quantity and report its uncertainty, compare two methods, and plan an experiment.", "{lab}" + PF + "statistics.pdf"),
        ("Statistics 110: Probability", "Joe Blitzstein · Harvard", "Lectures, handouts, practice problems, and a free online edition of the textbook by Blitzstein and Hwang.", "https://stat110.hsites.harvard.edu/"),
        ("An Introduction to Statistical Learning", "James, Witten, Hastie, Tibshirani · free book", "A clear introduction to statistical learning, with labs in R and Python.", "https://www.statlearning.com/"),
    ]),
    ("Optimization", [
        (PRIMER("Optimization"), "Suhas Sreehari · 51 pages, with a cheat sheet and a glossary", "How to write an imaging or learning problem as an optimization problem, choose a method, and check the answer.", "{lab}" + PF + "optimization.pdf"),
        ("EE364A: Convex Optimization I", "Stephen Boyd · Stanford lecture videos", "All 19 lectures of Boyd's Stanford course, with slides and notes. Watch them alongside the book.", "https://see.stanford.edu/Course/EE364A"),
        ("Convex Optimization", "Stephen Boyd and Lieven Vandenberghe · free book", "The standard reference for convex problems and how to solve them.", "https://web.stanford.edu/~boyd/cvxbook/"),
    ]),
    ("Signals, information and estimation", [
        (PRIMER("Signals, information and estimation"), "Suhas Sreehari · 49 pages, with a cheat sheet and a glossary", "Frequencies, sampling, and filters, how to measure information, and the limits on the accuracy of an estimate.", "{lab}" + PF + "signals-information-estimation.pdf"),
        ("Signals and Systems (RES.6-007)", "Alan V. Oppenheim · MIT OpenCourseWare", "Video lectures on the foundations of signal processing.", "https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/"),
    ]),
    ("Data science and machine learning", [
        (PRIMER("Data science"), "Suhas Sreehari · 52 pages, with a cheat sheet and a glossary", "How to choose, train, and evaluate a model, with sections on attention, language models, and AlphaGo.", "{lab}" + PF + "data-science.pdf"),
        ("Mathematics for Machine Learning", "Deisenroth, Faisal, Ong · free book", "The linear algebra, calculus, and probability you need for machine learning, in one book.", "https://mml-book.github.io/"),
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
        out += f'<h3 style="margin-top:30px">{e(g)}</h3><div class="grid{" two" if len(items) == 4 else ""}">' + "".join(
            f'<div class="card res"><a class="t" href="{u}">{e(t)}</a><span class="meta">{e(m)}</span><span>{e(d)}</span></div>' for t, m, d, u in items) + "</div>"
    return out
# ---------------------------------------------------------------- Software
COURSE = TEACH + "math-for-ai/"
COLAB = "https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/"
RES = PI_SITE + "/assets/resources/"
def buttons(links):
    return '<p class="soft-links">' + "".join(f'<a class="btn ghost" href="{l[1]}"{f' data-os="{l[2]}"' if len(l) > 2 else ""}>{e(l[0])}</a>' for l in links) + "</p>"

# The button for the computer of the reader gets a color. If we cannot tell which computer it is, all buttons look the same.
THIS_COMPUTER = """<script>(function(){var u=navigator.userAgent,k='';if(/iPhone|iPad|iPod|Android|CrOS/.test(u)||/Macintosh/.test(u)&&navigator.maxTouchPoints>1)return;if(/Windows NT/.test(u))k='win';else if(/Macintosh/.test(u))k='mac';else if(/Ubuntu|Debian/.test(u))k='deb';else if(/Fedora/.test(u))k='rpm';var b=k&&document.querySelector('[data-os='+k+']');if(b)b.classList.remove('ghost')})()</script>"""

# Each piece of software has a block on the Resources page and a page of its own: file, name, status, one sentence, page content.
SOFTWARE = [
    ("dog-n-pony.html", "dog-n-pony slides maker", "Version 3.2", "An app for LaTeX slides on Windows, Mac, and Linux, and a LaTeX template.",
     '<img src="assets/dog-n-pony.svg" alt="The logo of dog-n-pony: a dog and a pony rest against each other." width="250" height="194" style="display:block;background:#fff;border-radius:22px;padding:22px 26px 0;margin:0 0 22px;box-sizing:content-box;max-width:100%">'
     "<p>With dog-n-pony, you can make slides in LaTeX by pointing and typing. The app comes with the LaTeX template, so you only need the template by itself if you would like to use another LaTeX editor. Prof. Sreehari made both.</p>"
     '<div class="grid two"><div class="card"><h3>App</h3>'
     + buttons([("Windows (.exe)", RES + "dog-n-pony-windows.exe", "win"), ("Mac (.dmg)", RES + "dog-n-pony-mac.dmg", "mac"), ("Ubuntu, Debian (.deb)", RES + "dog-n-pony.deb", "deb"), ("Fedora (.rpm)", RES + "dog-n-pony.rpm", "rpm")])
     + '</div><div class="card"><h3>LaTeX template</h3>' + buttons([("Download (.zip)", RES + "dog-n-pony-latex-template.zip")])
     + "</div></div>" + buttons([("User manual (PDF)", RES + "dog-n-pony-manual.pdf")]) + THIS_COMPUTER
     + '<h2>The app</h2><img class="wide" src="assets/dog-n-pony-simple.png" alt="The simple interface, with the list of slides at the left, one slide with an owl and a mouse, and the options of a list at the right." loading="lazy">'
     "<p>In the app, you see each slide as LaTeX typesets it, and you change a text, an equation, or a picture on the slide itself. A deck is an ordinary LaTeX file, so you can also edit it with any other program, and you can go back to the file at any time. The app has its own window on all three systems, and it saves your deck every two minutes.</p>"
     "<p>You can start with a blank deck, or open a Beamer deck that you already have. If you only have a PDF, the app makes a new deck in which each page is a picture. You can write and draw on these pages, and add new slides.</p>"
     "<p>You can place doodles, handwriting, shapes, and arrows on a slide, and group them. You can add sound and video, choose the color of the slides, and use your own logo. Post-its are notes for yourself. They do not appear when you present, and you can choose whether to include them in a PDF or a web page.</p>"
     "<p>You can also write a question at the bottom of a slide. The arrow beside it goes to the next slide, to another slide, to a web page, or to a file.</p>"
     "<p>If you enter the length of your talk, the app shows how many minutes are left for other slides. While you present, it shows the time that remains.</p>"
     "<h2>Two interfaces</h2><p>The picture above is the simple interface, and it also has dark colors. In the settings, you can change to the cockpit, which looks like the flight deck of a space shuttle and has all controls in view.</p>"
     '<img class="wide" src="assets/dog-n-pony-cockpit.png" alt="The cockpit, with lamps and displays at the top, switches at the right, and keys for the background, the zoom, and presenting at the bottom." loading="lazy">'
     "<h2>Installing the app</h2><ul class=\"plain\"><li><b>Windows 10 or later:</b> Open the .exe file. If Windows shows a blue window, choose More info, and then Run anyway. The app is then in the Start menu.</li>"
     "<li><b>Mac with macOS 11 or later:</b> Open the .dmg file, and drag the app into Applications. If macOS says that it cannot check the app, open System Settings, go to Privacy &amp; Security, and choose Open Anyway.</li>"
     "<li><b>Ubuntu and Debian:</b> Run <code>sudo apt install ./dog-n-pony.deb</code> in the folder with the file. This also installs LaTeX. It is a large download, so the first installation can take half an hour or longer.</li>"
     "<li><b>Fedora:</b> Run <code>sudo dnf install ./dog-n-pony.rpm</code> in the folder with the file.</li></ul>"
     "<p>The messages on Windows and Mac appear because our installers do not have a paid certificate. On Windows and Mac, you also need LaTeX, such as MiKTeX, TeX Live, or MacTeX, to see the slides. Older versions of this app had the name CICI Slides.</p>"
     "<p>We have tested the app on Ubuntu. We have not seen this version on a Mac, a Windows computer, or Fedora yet, so please tell us how it works for you. If the window cannot open, the app opens in your browser.</p>"
     + "<h2>The LaTeX template</h2><p>You can also write your slides in any LaTeX editor, without the app. The template is for research talks, lectures, and handouts, and we use it in the lab. It is built on Beamer, so you can still use <code>\\pause</code>, overlays, and frames from your old Beamer slides. "
       "Prof. Sreehari based the look on the slides he makes for his own research talks.</p>"
       "<p>You can explain the parts of an equation, draw boxes and arrows, stack images, add videos and quizzes, and print citations at the bottom of a slide. The default color is deep purple, and you can change it.</p>"
       "<h2>Three looks</h2><div class=\"grid\">"
       + "".join(f'<div class="card look"><a href="{RES}{pdf}"><img src="assets/{img}" alt="{e(n)} look, sample page" loading="lazy"></a><h3>{e(n)}</h3><p><code>{o}</code></p><p>{e(d)}</p><p><a href="{RES}{pdf}">See the sample (PDF)</a></p></div>'
                 for n, o, d, img, pdf in [
                     ("Standard", "look=standard", "For research talks, lectures, and group meetings. You get this look if you do not choose one.", "slides-standard.png", "demo.pdf"),
                     ("Plenary", "look=plenary", "For keynote-style talks, with dark slides and large centered type.", "slides-plenary.png", "demo-plenary.pdf"),
                     ("Handout", "look=handout", "For pages to read later, with a cover page and three columns.", "slides-handout.png", "demo-handout.pdf")])
     + """</div><h2>Doodles</h2>
<img class="wide" src="assets/slides-doodles.png" alt="A slide with a doodle of a telescope, an owl, and two stars." loading="lazy">
<p>The template has a catalog of 985 hand-drawn pictures, such as animals, laboratory equipment, monuments, and maps. It also has handwriting, shapes, and arrows. A Python script puts the pictures together, without AI and without the internet.</p>
<pre><code>\\doodle[height=15mm]{koala}
\\handwrite[size=20pt, angle=-5]{We **love** x^{2}}
\\doodles{telescope 72,80 38; owl 90,80 18; arrow 60,40 70,45 text "look up"}</code></pre>
<p>The last command draws on top of the whole slide. Each drawing has a place, from 0,0 at the top left to 100,100 at the bottom right, and a height in percent of the slide. Please compile with <code>-shell-escape</code>, so that LaTeX can start the script.</p>
<h2>Sound and video</h2>
<p>You can put a sound or a video anywhere on a slide. A video is a 16:9 rectangle with a picture or with words, or a button. A sound is a button, or it plays in the background of one slide, of several slides, or of the whole talk.</p>
<pre><code>\\slidevideo[at={72,50}, width=45, poster=owl.jpg]{owl.mp4}
\\slidevideo[button, at={20,85}, label={Watch the owl}]{owl.mp4}
\\slideaudio[at={80,85}, label={Hear the owl}]{owl.mp3}
\\slideaudio[background, slides=3, volume=40]{rain.mp3}</code></pre>
<p>They play in the app, and in the web page from <code>dog-n-pony-present.py</code>. In a PDF viewer, a click opens the file in another program if the viewer allows it. Please keep the files in the same place beside the PDF.</p>
<h2>Post-its</h2>
<p>A post-it is a note for yourself on a slide. It is not in the PDF, unless you write <code>\\showpostits</code> in the preamble.</p>
<pre><code>\\postit[at={70,12}, color=pink]{Ask for a better picture}</code></pre>
<h2>Color of the slides</h2>
<p>Each slide, or the whole deck, can have another color in the background. Every color comes in a light and in a very dark version, and the text changes with it.</p>
<pre><code>\\usetheme[background=light blue]{dog-n-pony}
\\begin{frame}[background=dark forest green]{Slide title}</code></pre>
<h2>Papers and equations when you hover</h2>
<p>If you write <code>\\hover</code> before a citation or a reference to an equation, the slide shows the paper or the equation while the mouse is on it. When the mouse leaves, it disappears.</p>
<pre><code>We follow \\hover\\cite{sreehari2016} and use \\hover\\eqref{eq:map}.</code></pre>
<p>This works in the app. We also made it for Adobe Acrobat, but we have not tested it there yet. Most other PDF viewers do not have this action. For them, <code>python3 dog-n-pony-present.py talk.pdf</code> makes a web page from which you can present in any browser.</p>
<h2>Older slides</h2>
<p>Until version 2.7, the template had the name CICI Slides. Your old slides still compile with the old files in their folder. To use the new version, write <code>{dog-n-pony}</code> in place of <code>{cici}</code> in the line with <code>\\usetheme</code>, and change <code>cici</code> to <code>pony</code> in commands such as <code>\\ciciGradient</code>. The app can make these changes for you when you open the slides.</p>
<h2>Getting started with the template</h2>
<ol class="plain">
<li>Install a full TeX distribution, such as TeX Live, MacTeX, or MiKTeX.</li>
<li>Unzip the template, and put your slides into this folder.</li>
<li>For the doodles, you also need Python 3.8 or later.</li>
<li>Compile with LuaLaTeX or XeLaTeX. Do this at least twice, because the labels on equations and the arrows are only in the right place after the second run.</li>
</ol>
<pre><code>latexmk -lualatex -shell-escape talk.tex</code></pre>
<p>Here is a short example. For a longer one, open <code>starter.tex</code> in the zip file.</p>
<pre><code>\\documentclass[aspectratio=169,9pt]{beamer}
\\usetheme{dog-n-pony}
\\logo{\\includegraphics{ourlogo}}   % your logo, if you have one

\\title{Title of the talk}
\\author{Your name}
\\institute{Your institution}

\\begin{document}

\\begin{frame}[plain]
  \\titlepage
\\end{frame}

\\begin{frame}{Slide title}{Optional subtitle}
  \\begin{itemize}
    \\item First point
    \\item Second point, with \\important{the key term} marked
  \\end{itemize}
  \\takeaway{The one sentence you want people to remember.}
\\end{frame}

\\end{document}</code></pre>
<p>You will find every option and command in the manual.</p>"""
     + "<h2>Questions and problems</h2>"
     f'<p>If something does not work, please write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
]
def soft_block(f, name, status, line):
    cls = "tag soft" if status == "In development" else "tag"
    return (f'<a class="card soft block" href="{{lab}}{f}"><span><span class="{cls}">{e(status)}</span></span><b class="name">{e(name)}</b><span class="line">{e(line)}</span>'
            '<span class="go">Open</span></a>')

START = ("Starting points", [
    (PRIMER("Interdisciplinary research"), "Suhas Sreehari · 47 pages, with a cheat sheet and a glossary", "How to find a problem in another field, write the first message, prepare the first meeting, and have a useful result in two weeks.", "{lab}" + PF + "interdisciplinary-research.pdf"),
    ("CICI Lab Primers: Mind maps and cheat sheets", "Suhas Sreehari · 14 pages", "The mind maps and cheat sheets of the seven research primers in one file.", "{lab}" + PF + "mind-maps-and-cheat-sheets.pdf"),
    ("CICI Lab Technical Writing Framework", "Suhas Sreehari · 11 pages", "The guide we use when we write papers, proposals, and theses, with a checklist.", COURSE + "files/final-project/cici-lab-writing-framework.pdf"),
    ("Why study mathematics in the age of AI", "Suhas Sreehari · one page", "Three recent breakthroughs in mathematics, and five reasons to study it.", COURSE + "files/why-study-mathematics.pdf"),
])
PRIMERS = ("Python and LaTeX", [
    (PRIMER("Python for beginners"), "Suhas Sreehari · 40 pages, with a cheat sheet", "From a first line of code to matrices, data files, and plots, with ten bugs to find.", COURSE + "files/primers/python-primer.pdf"),
    (PRIMER("LaTeX for beginners"), "Suhas Sreehari · 25 pages, with a cheat sheet", "Reports with equations, tables, and figures, and slides with the dog-n-pony theme.", COURSE + "files/primers/latex-primer.pdf"),
    ("Practice notebook for the Python primer", "Suhas Sreehari · Jupyter notebook", "The practice problems of the Python primer, ready to run on your computer or in Colab.", "https://colab.research.google.com/github/ssreehari/ssreehari.github.io/blob/main/teaching/math-for-ai/files/primers/python-primer.ipynb"),
    ("Starter files for the LaTeX primer", "Suhas Sreehari · zip file", "A report that compiles, for homework and lab reports.", COURSE + "files/primers/latex-starter.zip"),
])
RESOURCES = [
    ("software", "Software", "<p>We made this for our own talks and lectures. You are welcome to use it.</p>"
     '<div class="grid two">' + "".join(soft_block(f, n, st, li) for f, n, st, li, _ in SOFTWARE) + "</div>"
     f'<p style="margin-top:24px">We will add the code from our <a href="{{lab}}research.html">research projects</a> here as we release it.</p>'),
    ("learning", "Learning", "<p>Most of these are free. In each group, we suggest starting with the first item.</p>" + res_groups([START, PRIMERS] + learning)),
    ("inspiration", "Inspiration", "<p>These are talks we like on whales, the ocean, and the future of AI.</p>" + res_groups(videos)),
]
RES_LEAD = "Software we have made, books and courses we recommend, and talks that inspire us."
resources = shared_page("resources", "Resources", RES_LEAD, RESOURCES)

# ---------------------------------------------------------------- Contact
contact = hero("Contact", "Get in touch",
               "Write to Prof. Sreehari about collaboration, joining the lab, or the courses.", stripes=False)
contact += band('<div class="grid">'
                f'<div class="card"><h3>Prof. Suhas Sreehari</h3><p class="contact-line"><a href="mailto:{EMAIL}">{EMAIL}</a></p>'
                '<p>Engineering Building E315<br>The University of Texas at El Paso<br>500 W University Ave, El Paso, TX 79968</p>'
                '<p class="muted">Office hours by appointment. Spring 2027 hours will be posted here.</p></div>'
                '<div class="card"><h3>Prospective students</h3>'
                '<p>We have two open PhD positions. Please email your CV, transcript, a one-page research statement, and any papers or code you have written. '
                'Read the <a href="research.html">research page</a> first and tell us which project interests you and why. PhD applicants should also apply through the <a href="https://www.utep.edu/graduate/apply-now/apply-now.html">UTEP Graduate School application page</a>.</p>'
                '<p><a class="btn" href="apply.html">How to apply</a></p>'
                '<p>UTEP juniors and seniors can join through the ECE undergraduate research program. Email with your transcript and a few lines on what you want to learn.</p></div>'
                "</div>")
contact += band("<h2>Topics for collaboration</h2>" + TOPICS_NOTE + topics_html(), alt=True, id="collaborate")

apply = hero("Join the lab", "Applications",
             "Please read this page before you write to us. You will find out how we work, why we do this work, "
             "and what we look for in your statement and your letters of reference.")
apply += band("<h2>Our approach</h2>"
              "<p>We start from problems that matter to people and to the planet, and we work back to the mathematics and computing they need. "
              "Good research often begins with a question you keep thinking about. We look for students who notice when a result looks odd "
              "and want to find out why.</p>"
              "<p>At the start, we usually do not know how to solve the problem. You will try ideas that fail, and that is part of the work. "
              "If you tried something carefully and it did not work, we want to hear about that too. "
              "We also like working with students who help their labmates, because nobody can solve these problems alone.</p>")
apply += band("<h2>Our motivation</h2>"
              "<p>AI and computing now affect how people receive medical care, how ships cross the ocean, and who can afford the newest tools. "
              "We want these tools to cost little to run, to use less energy and water, and to reach people who are often left out, "
              "such as small clinics, field stations, and people whose only computer is a phone.</p>"
              "<p>We want a future in which everyone shares the benefits of this technology and the planet stays healthy. "
              "If you want to work toward that future, we would like to hear from you.</p>", alt=True)
tips = [
    "Begin with one problem you care about, and tell us why you care about it.",
    "Describe something you built, proved, or measured. Tell us what you learned from it, including what went wrong.",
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
    "research.html": ("Research", "Current research, select past research, and publications of the CICI Lab at UTEP.", research),
    "members.html": ("Members", "The director and students of the CICI Lab at UTEP.", members),
    "teaching.html": ("Teaching", "Courses taught by Prof. Suhas Sreehari, with links to course pages.", teaching),
    "resources.html": ("Resources", "Software from the CICI Lab, books and courses we recommend, and talks that inspire us.", resources),
    "contact.html": ("Contact", "How to reach the CICI Lab, apply, or propose a collaboration.", contact),
    "apply.html": ("How to apply", "How to apply to the CICI Lab at UTEP: how we work, why we do this work, how to write a strong statement, and what PhD reference letters should cover.", apply),
}
for f, (t, d, b) in CONTENT.items():
    h = page(f, t, d, b)
    if f == "members.html": h = h.replace("</head>", PEOPLE_CSS + "</head>")
    if f == "teaching.html":                         # a Jekyll page, see above. main.css has the styles of the personal page.
        h = "---\nlayout: null\npermalink: /cicilab/teaching.html\n---\n" + h.replace('<link rel="stylesheet" href="assets/style.css', '<link rel="stylesheet" href="/assets/css/main.css">\n<link rel="stylesheet" href="assets/style.css', 1).replace("</head>", "<style>.card.course,.band.alt .card.course{padding:26px 30px;border-radius:16px;background:var(--course)}@media(max-width:760px){.card.course{padding:22px 20px}}</style>\n</head>", 1)
    (ROOT / f).write_text(h)
for f, name, status, line, content in SOFTWARE:
    parts = re.split(r"<h2>(.*?)</h2>", content)
    b = hero('<a href="resources.html#software">Software</a>', e(name), e(line), stripes=False) + band(parts[0])
    for n in range(1, len(parts), 2):
        b += band(f"<h2>{parts[n]}</h2>{parts[n + 1]}", alt=bool(n % 4 == 1))
    (ROOT / f).write_text(page(f, name, line, b, parent="resources.html"))
(ROOT / "software.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Software | CICI Lab</title>'
    '<meta http-equiv="refresh" content="0; url=resources.html#software"></head><body><p>Our software is now on the <a href="resources.html#software">Resources page</a>.</p></body></html>\n')
for f in ("shuttle-launch-lab.html", "python-practice-notebook.html"):      # these are on the course page now
    (ROOT / f).write_text('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Mathematics for AI</title>'
        f'<meta http-equiv="refresh" content="0; url={COURSE}"></head><body><p>You will find this on the <a href="{COURSE}">course page</a>.</p></body></html>\n')
print("built", len(CONTENT) + len(SOFTWARE), "pages")
