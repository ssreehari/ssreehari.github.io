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
<p>Save paper, save the planet. Everything here stays up to date online, and it reads well on a phone.</p>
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
    ("Small reasoning models on everyday devices", "Models that reason well with little memorized knowledge, small enough to run on a phone or laptop."),
    ("Learning without sharing data", "Separable and federated learning for institutions that cannot share raw data, such as hospitals and field stations."),
    ("Multimodal sensing for ocean health", "Combining satellite imagery, animal tag telemetry, hydrophones and weather records to understand whale movement and ocean condition."),
    ("Computational imaging and inverse problems", "Reconstruction for MRI and microscopy, building on Plug-and-Play Priors and Consensus Equilibrium."),
    ("Learning across patients to adapt cancer treatment", "Using treatment records from a cohort to propose better next steps for an individual patient."),
    ("Reliable agents built from small, tested parts", "Composing AI agents from units that can each be tested, then reused across tasks."),
    ("The energy and water cost of AI", "Measuring the energy and water that large models use, and designing methods that solve the same problems with far less."),
    ("Economics after generative AI", "The state an economy settles into after a sequence of new technologies, regulations and ways of living."),
]
def topics_html():
    return '<ul class="topics">' + "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in TOPICS) + "</ul>"

TOPICS_NOTE = (f'<p>If one of these is close to your work, please write to Prof. Sreehari at '
               f'<a href="mailto:{EMAIL}">{EMAIL}</a> with a few lines about your problem and your data. '
               'We are glad to hear from academic groups, agencies, clinicians, conservation organizations and companies.</p>')

# ---------------------------------------------------------------- About
pillars = [
    ("Sustainable and responsible AI", "We build small models that keep reasoning separate from memorized facts. Such models can run on phones and laptops and use far less power and water than models in data centers."),
    ("Planetary health", "We are starting an ocean research program that will combine satellite, tag and acoustic data to study how whales move and how human activity changes their behavior."),
    ("Human technology", "We reconstruct images from incomplete measurements, and we study how treatment records from many patients can guide care for a new patient."),
]
news = [
    ("Dec 2026", "Prof. Sreehari presented the poster “Reasoning-Forward Models: Shrinking the Data Center Footprint of Super Intelligence by Separating Reasoning from Memorized Knowledge” at the AGU Fall Meeting in San Francisco."),
    ("Dec 2026", "Prof. Sreehari was elected to the IEEE technical committee on computational imaging."),
    ("2026", "Prof. Sreehari was selected by the National Academy of Engineering for the China-America Frontiers of Engineering symposium."),
    ("Spring 2027", f'Prof. Sreehari teaches <a href="{TEACH}math-for-ai/">Mathematics for Artificial Intelligence</a> (ECE 4390/5390/6390) at UTEP.'),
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
     "When many weak and varied sources of evidence, such as satellite images, animal tags, sensors and patient records, give a better estimate than one strong source, and how far the combined estimate can be trusted. We study how to combine such records without moving all the data to one place."),
    ("Separating reasoning from knowledge",
     "How to keep a model's reasoning apart from the facts it has memorized, so that a small model can reason well within a field and retrieve facts only when a question needs them."),
    ("Training small language models",
     "How to train small language models that run on phones and laptops, use far less energy and water than models in data centers, and still solve hard reasoning problems."),
    ("The economy after generative AI",
     "The state an economy settles into after generative AI and the changes that follow it, such as new technologies, new ways of working, regulation and government action."),
]
about += band('<h2>Our research questions</h2>'
              '<p>We work on several questions at once. Each project on the <a href="research.html">research page</a> addresses one or more of them.</p>'
              '<ul class="topics qs">' + "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in questions) + '</ul>', alt=True)
about += band('<h2>Recent</h2><ul class="clean">' + "".join(
    f'<li><span class="year">{e(d)}</span>{t if "<a " in t else e(t)}</li>' for d, t in news) + "</ul>")
about += band('<h2>Join the lab</h2>'
              '<p>We have <mark>two open PhD positions</mark>, and we take a few junior and senior undergraduates each year through the ECE undergraduate research program. '
              'Students in the lab work toward fluency in mathematics and clear technical writing.</p>'
              '<p><a class="btn" href="apply.html">How to apply</a> <a class="btn ghost" href="contact.html">Contact the lab</a></p>', alt=True, id="join")

# ---------------------------------------------------------------- Research
projects = [
    ("ENTIRE: An Ensemble of Tiny Reasoners", "Active", "Sustainable AI",
     "Large language models store facts and reasoning in the same weights, which makes them large and expensive to run. In ENTIRE, we separate the two. "
     "Small expert reasoners for physics, mathematics, biology, economics and other fields hold the rules of their domain, a router chooses the expert for each question, "
     "and a knowledge fetcher retrieves facts only when a question needs them. A small language model converts the question into a graph of entities and relations. "
     "Each model reports when it does not know an answer. Our goal is to show that models small enough for a phone can solve most reasoning problems that today need a data center.",
     "First presented at the AGU Fall Meeting, December 2026."),
    ("AI for Everyone", "Active", "Sustainable AI",
     "Hospitals, field stations and companies often cannot share their data. We study separable learning, in which the data stays at each site and only trained models are shared, "
     "together with federated learning under differential privacy. The central question is how a model trained on one site's data should change what we learn from another site's data, "
     "so that small local models can be merged into one shared model.", ""),
    ("Multimodal fusion for ocean health", "Starting 2027", "Planetary health",
     "We are starting an ocean research program within the lab. It will combine satellite imagery, whale tag telemetry, hydrophone recordings, weather and seasonal data "
     "to map whale activity and migration, beginning with the North Atlantic right whale and the Rice's whales and sperm whales of the Gulf of Mexico. "
     "We want to help plan shipping routes that protect wildlife at little added cost. We also plan to estimate, as an inverse problem, "
     "the smallest change in human activity that would produce a specific improvement in ocean condition.", ""),
    ("Atomic Agents: Light, Testable, Reusable", "Active", "Sustainable AI",
     "AI agents fail in ways that are hard to trace. We build agents from small units we call atoms. Each atom makes one call to the outside world or one decision, "
     "has fixed inputs and outputs, and has a post-condition, so it can be tested on its own. We select a dictionary of atoms from logged agent traces "
     "and compose new agents from it. Joint work with Shruthi Kubatur.", ""),
    ("Learning the rules of cancer evolution", "In development", "Human technology",
     "We are developing methods that learn from treatment records across many patients and propose the next treatment step for an individual patient, starting with lung cancer. "
     "Pooling evidence across patients gives clinicians an advantage over a disease that evolves separately in each person. "
     "Joint work with Daniel Heller (Memorial Sloan Kettering Cancer Center).", ""),
    ("Tracing artifacts in generated images", "Active", "Human technology",
     "Diffusion models build an image through many denoising steps. When an image contains an artifact or a hallucinated object, "
     "we trace it to the step that introduced it and to the assumption about the image made at that step, so that the step can be corrected.", ""),
    ("Acoustic treatment for solid tumors", "Planned", "Human technology",
     "We plan to study focused ultrasound treatment for solid tumors, with treatment planned for each patient. This work begins in the lab's third year.", ""),
    ("Economics after generative AI", "Early stage", "Collective impact",
     "We study the state an economy converges to after a sequence of interventions, such as new technologies, new ways of life, regulation and government action. "
     "We draw on economic theory, control theory, behavioral science and history.", ""),
]
def tagcls(s):
    return {"Active": "tag", "Starting 2027": "tag soft", "In development": "tag soft"}.get(s, "tag dim")
from figures import FIGS, CSS as FIG_CSS
assert len(FIGS) == len(projects)
proj_html = '<div class="projects">' + "".join(
    f'<article class="card proj"><div class="figbox">{fig()}</div><div class="ptext"><span class="{tagcls(s)}">{e(s)}</span> <span class="tag dim">{e(a)}</span><h3>{e(t)}</h3><p>{e(d)}</p>'
    + (f'<p class="muted">{e(n)}</p>' if n else "") + "</div></article>" for (t, s, a, d, n), fig in zip(projects, FIGS)) + "</div>"

JOURNALS = [
    ("2018", "Plug-and-play unplugged: optimization-free reconstruction using consensus equilibrium", "G. T. Buzzard, S. H. Chan, S. Sreehari, C. A. Bouman", "SIAM Journal on Imaging Sciences, 11(3), 2001–2020", "https://arxiv.org/abs/1705.08983"),
    ("2016", "Plug-and-play priors for bright field electron tomography and sparse interpolation", "S. Sreehari, S. V. Venkatakrishnan, B. Wohlberg, G. T. Buzzard, L. F. Drummy, J. P. Simmons, C. A. Bouman", "IEEE Transactions on Computational Imaging, 2(4), 408–423", "https://arxiv.org/abs/1512.07331"),
    ("2014", "High frame-rate multichannel beam-scanning microscopy based on Lissajous trajectories", "S. Z. Sullivan, R. D. Muir, J. A. Newman, M. S. Carlsen, S. Sreehari, C. Doerge, N. J. Begue, R. M. Everly, C. A. Bouman, G. J. Simpson", "Optics Express, 22(20), 24224–24234", ""),
    ("2012", "Application of new classes of Mersenne primes for fast modular reduction for large-integer multiplication", "S. Sreehari, H. Wu, M. Ahmadi", "International Journal of Cyber-Security and Digital Forensics, 1(1), 15–19", ""),
]
CONFS = [
    ("2026", "Reasoning-forward models: shrinking the data center footprint of super intelligence by separating reasoning from memorized knowledge", "S. Sreehari", "AGU Fall Meeting, poster U23B-2867", ""),
    ("2025", "Differential geometric view of information flow in neural nets", "S. Sreehari, P. Ramuhalli, Liu", "IS&T Electronic Imaging, Computational Imaging", ""),
    ("2025", "Can adversarial manipulations undermine super-resolution algorithms?", "L. Lunga, S. Sreehari", "IS&T Electronic Imaging, Computational Imaging", ""),
    ("2023", "Bias-mitigated face ID using secure generative transforms", "S. Sreehari, H. Santos-Villalobos", "SPIE Applications of Machine Learning", ""),
    ("2023", "Measuring transform invertibility with computational metrics", "A. Bhaduri, H. Santos-Villalobos, S. Sreehari", "SPIE Applications of Machine Learning", ""),
    ("2020", "Visualization transforms of non-spatial data for convolutional neural networks", "S. Sreehari", "SPIE Applications of Machine Learning, vol. 11511, 115110K", ""),
    ("2017", "Multi-resolution data fusion for super-resolution electron microscopy", "S. Sreehari, S. V. Venkatakrishnan, K. L. Bouman, J. P. Simmons, L. F. Drummy, C. A. Bouman", "CVPR Workshops, 88–96", ""),
    ("2017", "Sparse sampling image reconstruction in Lissajous trajectory beam-scanning multiphoton microscopy", "Geiger, Newman, S. Sreehari, Sullivan, C. A. Bouman, G. J. Simpson", "SPIE High-Speed Biomedical Imaging and Spectroscopy, vol. 10076, 1007606", ""),
    ("2015", "Rotationally-invariant non-local means for image denoising and tomography", "S. Sreehari, S. V. Venkatakrishnan, L. F. Drummy, J. P. Simmons, C. A. Bouman", "IEEE International Conference on Image Processing, 542–546", ""),
    ("2015", "Advanced prior modeling for 3D bright field electron tomography", "S. Sreehari, S. V. Venkatakrishnan, L. F. Drummy, J. P. Simmons, C. A. Bouman", "SPIE Computational Imaging XIII, vol. 9401, 940108", ""),
    ("2012", "Fast modular reduction for large-integer multiplication for cryptosystem application", "S. Sreehari, H. Wu, M. Ahmadi", "DICTAP, 226–229", ""),
]
BOOKS = [("2027", "Mathematical Fluency", "S. Sreehari", "Book in preparation", ""),
         ("2027", "A Computational Imaging Anthology", "S. Sreehari", "Book in preparation", "")]
PATENTS = [("2024", "Bias-mitigated face ID systems using mix-and-matched generative networks", "", "US patent pending (provisional filed 2023)", ""),
           ("2019", "High frame-rate multichannel beam-scanning microscopy", "", "US Patent 10,409,047 B2", ""),
           ("2019", "Network based features for financial crime detection", "", "US provisional patent", "")]
THESES = [("2017", "PhD dissertation", "S. Sreehari", "Purdue University", ""),
          ("2012", "M.A.Sc. thesis", "S. Sreehari", "University of Windsor", "")]
def pubs(items):
    out = []
    for y, t, a, v, link in items:
        tl = f'<a href="{link}">{e(t)}</a>' if link else e(t)
        out.append(f'<div class="pub"><span class="year">{y}</span><span class="t">{tl}</span>'
                   + (f'<div>{e(a)}</div>' if a else "") + f'<div class="v">{e(v)}</div></div>')
    return "".join(out)

research = hero("Research", "Projects and publications",
                "Our projects range from small reasoning models and AI agents to ocean sensing, imaging, cancer treatment "
                "and the economics of generative AI.")
research += band("<h2>Projects</h2><p>Please write to us for details on any project.</p>" + proj_html)
research += band('<h2>Foundations</h2>'
                 '<p>Much of our imaging work builds on Plug-and-Play (PnP) Priors, which Prof. Sreehari developed during his PhD at Purdue. '
                 'With PnP, a denoiser can act as the prior model in an imaging inverse problem, so a reconstruction method can use the best available denoiser without changing the physical model. '
                 'PnP is used in more than 100 research labs and in Samsung Galaxy fingerprint sensors. '
                 'Consensus Equilibrium, developed with colleagues, extends the idea to several models that must agree on one answer.</p>'
                 '<p>This work received the IEEE Signal Processing Society Young Author Best Paper Award (2018) and the SIAM Imaging Sciences Best Paper Prize (2020). '
                 'It has been applied to electron microscopy, MRI reconstruction and biometric sensing.</p>', alt=True)
research += band("<h2>Topics for collaboration</h2>" + TOPICS_NOTE + topics_html(), id="collaborate")
research += band('<h2>Publications</h2><p class="muted">For citation counts, see Google Scholar. Names of collaborators appear as in the published papers.</p>'
                 "<h3 style=\"margin-top:28px\">Books in preparation</h3>" + pubs(BOOKS)
                 + "<h3 style=\"margin-top:28px\">Select journal articles</h3>" + pubs(JOURNALS)
                 + "<h3 style=\"margin-top:28px\">Select conference papers</h3>" + pubs(CONFS)
                 + "<h3 style=\"margin-top:28px\">Patents</h3>" + pubs(PATENTS)
                 + "<h3 style=\"margin-top:28px\">Theses</h3>" + pubs(THESES), alt=True, id="publications")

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
               "The lab began at UTEP in 2026. Its members are its director, two undergraduate researchers and collaborators at UTEP and other institutions.", stripes=False)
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
     "an oral final exam with a presentation and one field trip, with some classes taught outdoors around live examples. "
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
        ("3 principles for creating safer AI", "Stuart Russell · TED2017", "Russell argues that machines should remain uncertain about human preferences, and explains why that makes them safer.", "https://www.ted.com/talks/stuart_russell_3_principles_for_creating_safer_ai"),
        ("AI is dangerous, but not for the reasons you think", "Sasha Luccioni · TEDWomen 2023", "The present-day costs of AI, including carbon emissions, energy use, copyright and bias.", "https://www.ted.com/talks/119420"),
        ("How I'm fighting bias in algorithms", "Joy Buolamwini · TEDxBeaconStreet 2016", "How a face detector that could not see her face led to the Algorithmic Justice League.", "https://www.ted.com/talks/joy_buolamwini_how_i_m_fighting_bias_in_algorithms"),
    ]),
]
learning = [
    ("Linear algebra", [
        ("Essence of Linear Algebra", "Grant Sanderson (3Blue1Brown) · video series", "The geometric picture behind matrices, determinants and eigenvectors. Watch this before any course.", "https://www.3blue1brown.com/topics/linear-algebra"),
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
        ("Mathematics for Machine Learning", "Deisenroth, Faisal, Ong · free book", "The linear algebra, calculus and probability that machine learning uses, in one place.", "https://mml-book.github.io/"),
        ("Deep Learning: Foundations and Concepts", "Chris Bishop and Hugh Bishop · book, free to read online", "A modern textbook on deep learning.", "https://www.bishopbook.com/"),
        ("Neural Networks: Zero to Hero", "Andrej Karpathy · video course", "Build neural networks and a small language model from scratch, in code.", "https://karpathy.ai/zero-to-hero.html"),
        ("Practical Deep Learning for Coders", "fast.ai · free course", "A top-down course that gets you training models in the first lesson.", "https://course.fast.ai/"),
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
resources = hero("Resources", "Talks and learning resources",
                 "Talks on whales, the ocean, conservation and the risks of AI, and free material we recommend to students learning the mathematics behind our work.", stripes=False)
resources += band("<h2>Talks</h2>" + res_groups(videos))
resources += band("<h2>Learning by topic</h2><p>Most of these are free. In each group, we suggest starting with the first item.</p>" + res_groups(learning), alt=True)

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
             "Please read this page before you write to us. It explains how we work, why we do this work, "
             "and what we look for in a statement and in letters of reference.")
apply += band("<h2>How we work</h2>"
              "<p>We start from problems that matter to people and to the planet, and we work back to the mathematics and computing they need. "
              "Good research often begins with a question you keep thinking about. We look for students who notice when a result looks odd "
              "and keep asking why until they understand it.</p>"
              "<p>Most of our problems have no clean answer at the start. You will try ideas that fail, and that is part of the work. "
              "We value a careful attempt that did not work, together with an honest account of why it did not. "
              "We also value students who help their labmates, since the problems we take on are larger than any one person.</p>")
apply += band("<h2>Why we do this work</h2>"
              "<p>AI and computing now affect how people receive medical care, how ships cross the ocean, and who can afford the newest tools. "
              "We want these tools to cost little to run, to use less energy and water, and to reach people who are often left out, "
              "such as small clinics, field stations and people whose only computer is a phone.</p>"
              "<p>We want a future in which everyone shares the benefits of this technology and the planet stays healthy. "
              "If you want to work toward that future, we would like to hear from you.</p>", alt=True)
tips = [
    "Begin with one problem you care about, and say why it matters to you. Be specific.",
    "Describe something you built, proved or measured. Tell us what you learned from it, including what went wrong.",
    "Make clear which parts of the work you did yourself and which parts others did.",
    "Read our research page and name the project closest to your interests. Explain the connection in your own words.",
    "Describe your record as it is. If you have not published yet, tell us what you have built or tried instead.",
    "Keep the statement to one page. Plain words and short sentences are easier to read and easier to trust.",
    "Write it yourself. You may use a tool to check grammar, but the ideas and the voice should be yours.",
]
apply += band("<h2>Writing your statement</h2>"
              "<p>Your statement is the best way for us to get to know you before we meet. A strong statement is <mark>specific and honest</mark>.</p>"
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
              "<p>A detailed letter from someone who supervised your project tells us more than a short letter from a well-known name.</p>", alt=True)
apply += band("<h2>Applying</h2>"
              "<ol class=\"plain\">"
              f"<li>Email Prof. Sreehari at <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with your CV, transcript, one-page statement, and any papers or code you have written. "
              "Tell us which project interests you.</li>"
              "<li>Apply to the PhD program in Electrical and Computer Engineering through the UTEP Graduate School, and name Prof. Sreehari in your application.</li>"
              "</ol>"
              f"<p><a class=\"btn\" href=\"https://www.utep.edu/graduate/apply-now/apply-now.html\">UTEP Graduate School application</a> <a class=\"btn ghost\" href=\"contact.html\">Contact the lab</a></p>"
              "<p class=\"muted\">UTEP juniors and seniors can join the lab through the ECE undergraduate research program. "
              "Email us your transcript and a few lines on what you want to learn.</p>")

CONTENT = {
    "index.html": ("About", "The CICI Lab (Computational Intelligence for Collective Impact) at UTEP Electrical and Computer Engineering, directed by Prof. Suhas Sreehari.", about),
    "research.html": ("Research", "Projects, publications and collaboration topics of the CICI Lab at UTEP.", research),
    "members.html": ("Members", "The director, students and collaborators of the CICI Lab at UTEP.", members),
    "teaching.html": ("Teaching", "Courses taught by Prof. Suhas Sreehari, with links to course pages.", teaching),
    "resources.html": ("Resources", "Talks on whales, conservation and AI risk, and learning resources by topic.", resources),
    "contact.html": ("Contact", "How to reach the CICI Lab, apply, or propose a collaboration.", contact),
    "apply.html": ("How to apply", "How to apply to the CICI Lab at UTEP: how we work, why we do this work, how to write a strong statement, and what PhD reference letters should cover.", apply),
}
for f, (t, d, b) in CONTENT.items():
    (ROOT / f).write_text(page(f, t, d, b))
print("built", len(CONTENT), "pages")
