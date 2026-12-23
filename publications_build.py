# Builds _includes/publications.html, the list on research-publications.html (/research/publications/). Edit the entries below, then run: python3 publications_build.py
# Each paper gets small buttons: Abstract (opens the official abstract page), Key idea,
# Applications, Cite (BibTeX) and Full paper. A button is left out when its field is empty.
import html, pathlib, re

e = html.escape

POSTERS = [
    dict(key="sreehari2026reasoning", kind="misc", authors=["S. Sreehari"],
         title="Reasoning-forward models: shrinking the data center footprint of super intelligence by separating reasoning from memorized knowledge",
         venue="AGU Fall Meeting, poster U23B-2867, San Francisco", year=2026,
         poster="/assets/posters/agu-2026-reasoning-forward-models.pdf",
         idea=("In a large language model, reasoning and facts are stored in the same parameters. In this work, we keep them "
              "apart. We build the rules of reasoning into a small network, and we fetch the facts when a question needs them. "
              "In our first tests, mostly on synthetic data, networks with a few hundred parameters could reason with facts "
              "they had not seen in training."),
         apps=("We want to answer questions with models that need less electricity and cooling water than the large ones in data "
              "centers. We can also change a fact, such as an alarm level for a river, without training the network again. So "
              "far, we have tried this on rivers, ocean moorings, and problems in physics and mathematics. We have counted "
              "operations and timed the answers, and we will measure the energy next.")),
    dict(key="sreehari2026medical", kind="misc", authors=["S. Sreehari"],
         title="Medical imaging: are we actually leaving something on the table?",
         venue="National Academy of Engineering, China-America Frontiers of Engineering, Hong Kong", year=2026,
         poster="/assets/posters/nae-2026-medical-imaging.pdf",
         idea=("When we reconstruct an image with a neural network and the result is distorted, we want to know whether to "
              "blame the data or the network. In this work, we treat the distortion as curvature and write it in the form of "
              "Einstein's field equations, with one term for the network and one for the data. From these terms, we get two "
              "scores. With one, we can tell how badly the network fits the problem, and with the other, where we need better "
              "data."),
         apps=("In MRI, we usually keep only the magnitude of the signal and discard its phase. Without the phase, it is hard to "
              "tell bleeding from calcium deposits. We want to use our scores to decide when to collect more data and when to "
              "change the network. So far, we have tested the scores on CIFAR-10, a public set of small photographs.")),
]

JOURNALS = [
    dict(key="buzzard2018plug", kind="article",
         authors=["G. T. Buzzard", "S. H. Chan", "S. Sreehari", "C. A. Bouman"],
         title="Plug-and-play unplugged: Optimization-free reconstruction using consensus equilibrium",
         venue="SIAM Journal on Imaging Sciences", year=2018, volume="11", number="3", pages="2001--2020",
         note="The NSF funded further work on this idea with a $1.2M grant (Award #1763896).",
         abstract="https://arxiv.org/abs/1705.08983", paper="https://arxiv.org/pdf/1705.08983",
         idea=("In plug-and-play methods, we usually look for the image that minimizes one cost function. In this paper, we do "
              "without that cost function. We take several models of the image, such as a fit to the data and a denoiser, and "
              "look for the image on which they all agree. We call it the consensus equilibrium, and we show how to compute "
              "it."),
         apps=("We can use this to reconstruct images and to remove noise. In one example, we combined several neural network "
              "denoisers. We had not tuned any of them to the noise level, and together we got a better result from them than "
              "from any single one.")),
    dict(key="sreehari2016plug", kind="article",
         authors=["S. Sreehari", "S. V. Venkatakrishnan", "B. Wohlberg", "G. T. Buzzard", "L. F. Drummy", "J. P. Simmons", "C. A. Bouman"],
         title="Plug-and-play priors for bright field electron tomography and sparse interpolation",
         venue="IEEE Transactions on Computational Imaging", year=2016, volume="2", number="4", pages="408--423",
         doi="10.1109/TCI.2016.2599778",
         awards=["2020 SIAM Imaging Sciences Best Paper Prize", "2018 IEEE SPS Young Author Best Paper Award"],
         abstract="https://arxiv.org/abs/1512.07331", paper="https://arxiv.org/pdf/1512.07331",
         idea=("To reconstruct an image from few measurements, we need a prior model, which is a description of what we expect "
              "the image to look like. For many of the best denoisers, nobody has written one down. With plug-and-play "
              "priors, we use the denoiser itself in place of the prior model. We work out when this converges, and we use "
              "the answer to design a new non-local means denoiser."),
         apps=("We used it for bright field electron tomography and for filling in missing pixels in microscope images. When "
              "we need fewer measurements, we can scan faster and do less damage to the sample with the electron beam.")),
    dict(key="sullivan2014high", kind="article",
         authors=["S. Z. Sullivan", "R. D. Muir", "J. A. Newman", "M. S. Carlsen", "S. Sreehari", "C. Doerge", "N. J. Begue",
                  "R. M. Everly", "C. A. Bouman", "G. J. Simpson"],
         title="High frame-rate multichannel beam-scanning microscopy based on Lissajous trajectories",
         venue="Optics Express", year=2014, volume="22", number="20", pages="24224--24234", doi="10.1364/OE.22.024224",
         abstract="https://pmc.ncbi.nlm.nih.gov/articles/PMC4247188/", paper="https://pmc.ncbi.nlm.nih.gov/articles/PMC4247188/",
         idea=("We scan a laser across the sample with two fast mirrors, along a looping path called a Lissajous curve. If we "
              "use a short piece of the path, we get a quick, coarse image. If we use the whole path, we get a slower, "
              "sharper one. We get both from the same scan, and we estimate the pixels we missed with a model of the image."),
         apps=("We can record microscope video at up to about a thousand frames per second, on several detectors at once. We "
              "tested this with laser transmittance imaging and second harmonic generation microscopy.")),
    dict(key="sreehari2012mersenne", kind="article",
         authors=["S. Sreehari", "H. Wu", "M. Ahmadi"],
         title="Application of new classes of Mersenne primes for fast modular reduction for large-integer multiplication",
         venue="International Journal of Cyber-Security and Digital Forensics", year=2012, volume="1", number="1", pages="15--19",
         idea=("In modular reduction, we divide by a large number and keep the remainder. Most of the work is in the "
              "multiplications. We choose numbers related to Mersenne primes, and we can then replace those multiplications "
              "with additions and a few bit shifts."),
         apps=("In public-key cryptography, we multiply very large integers and reduce them again and again. With our choice "
              "of numbers, we can do this faster.")),
]

CONFS = [
    dict(key="sreehari2025differential", kind="inproceedings",
         authors=["S. Sreehari", "P. Ramuhalli", "F. Liu"],
         title="Differential geometric view of information flow in neural nets",
         venue="IS&T Electronic Imaging: Computational Imaging", year=2025, pages="141-1--141-10",
         doi="10.2352/EI.2025.37.14.COIMG-141",
         abstract="https://library.imaging.org/ei/articles/37/14/COIMG-141",
         idea=("We send a signal through a neural network and follow how its representation changes from layer to layer. We "
              "describe these changes with differential geometry, in the way one describes motion through space and time."),
         apps=("When a network has learned a poor representation, we want to find out where it went wrong. We can use this "
              "view to look for the cause and to explain the network's mistakes.")),
    dict(key="lunga2025adversarial", kind="inproceedings",
         authors=["L. Lunga", "S. Sreehari"],
         title="Can adversarial modifications undermine super-resolution algorithms?",
         venue="IS&T Electronic Imaging: Computational Imaging", year=2025, doi="10.2352/EI.2025.37.14.COIMG-152",
         abstract="https://library.imaging.org/ei/articles/37/14/COIMG-152",
         idea=("We try to fool super-resolution and classification models on purpose. We make misleading data points with "
              "generative adversarial networks and with SMOTE, a method for creating new examples between existing ones. Then "
              "we measure how much worse the models do."),
         apps=("We can test models for super-resolution, text and image classification, and face recognition in this way, and "
              "find their weak spots before we trust them.")),
    dict(key="sreehari2023bias", kind="inproceedings",
         authors=["S. Sreehari", "H. Santos-Villalobos"],
         title="Bias-mitigated face ID using secure generative transforms",
         venue="Proc. SPIE 12675, Applications of Machine Learning 2023", year=2023, pages="126750K", doi="10.1117/12.2677755",
         abstract="https://doi.org/10.1117/12.2677755",
         idea=("We turn each face into a picture of a natural landscape, using generative networks that we mix and match. In "
              "the landscape, we can no longer see the facial features that lead to bias, but we can still tell one person "
              "from another."),
         apps=("We can check a person's identity while keeping their face private and reducing bias.")),
    dict(key="bhaduri2023measuring", kind="inproceedings",
         authors=["A. Bhaduri", "H. Santos-Villalobos", "S. Sreehari"],
         title="Measuring transform invertibility with computational metrics",
         venue="Proc. SPIE 12675, Applications of Machine Learning 2023", year=2023, pages="126750F", doi="10.1117/12.2677717",
         abstract="https://doi.org/10.1117/12.2677717",
         idea=("To protect privacy, we can turn a face into another kind of image, such as a landscape. We then want to know "
              "how well we have hidden the face. We propose two metrics for this, and we use them to judge how hard it would "
              "be to get the face back."),
         apps=("Before we use such a transform in a face ID system, we can check whether someone could undo it.")),
    dict(key="sreehari2020visualization", kind="inproceedings",
         authors=["S. Sreehari"],
         title="Visualization transforms of non-spatial data for convolutional neural networks",
         venue="Proc. SPIE 11511, Applications of Machine Learning 2020", year=2020, pages="115110K", doi="10.1117/12.2572485",
         abstract="https://doi.org/10.1117/12.2572485",
         idea=("Convolutional neural networks are made for images, but we keep much of our data in tables. I propose two ways "
              "to turn a row of a table into an image, so that we can train a convolutional network on it."),
         apps=("We can use this to make predictions from tables. On simulated and real data, I got better predictions this way "
              "than with random forests or with neural networks trained on the tables directly.")),
    dict(key="sreehari2017multi", kind="inproceedings",
         authors=["S. Sreehari", "S. V. Venkatakrishnan", "K. L. Bouman", "J. P. Simmons", "L. F. Drummy", "C. A. Bouman"],
         title="Multi-resolution data fusion for super-resolution electron microscopy",
         venue="IEEE Conference on Computer Vision and Pattern Recognition (CVPR) Workshops", year=2017, pages="88--96",
         doi="10.1109/CVPRW.2017.146",
         abstract="https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Sreehari_Multi-Resolution_Data_Fusion_CVPR_2017_paper.html",
         paper="https://arxiv.org/pdf/1612.00874",
         idea=("We scan the whole sample at low resolution and a small part of it at high resolution. From the small part, we "
              "collect a library of image patches, and we learn from them how the material looks up close. We then use the "
              "library as the prior in plug-and-play to sharpen the rest of the scan. We need no other training data."),
         apps=("We can image larger samples in the electron microscope, in less time and with fewer electrons. On real "
              "microscope data, we increased the resolution by factors of 4 to 16.")),
    dict(key="geiger2017sparse", kind="inproceedings",
         authors=["A. C. Geiger", "J. A. Newman", "S. Sreehari", "S. Z. Sullivan", "C. A. Bouman", "G. J. Simpson"],
         title="Sparse sampling image reconstruction in Lissajous trajectory beam-scanning multiphoton microscopy",
         venue="Proc. SPIE 10076, High-Speed Biomedical Imaging and Spectroscopy II", year=2017, pages="1007606",
         doi="10.1117/12.2253514", awards=["SPIE Best Paper Award"],
         abstract="https://doi.org/10.1117/12.2253514",
         idea=("We scan a laser along Lissajous curves and measure only some of the pixels. We also image several depths at "
              "once by separating them in time. Afterwards, we reconstruct the pixels we did not measure."),
         apps=("We can image living cells quickly with multiphoton microscopy. We may be able to record the volume of a whole "
              "cell every millisecond.")),
    dict(key="sreehari2015rotationally", kind="inproceedings",
         authors=["S. Sreehari", "S. V. Venkatakrishnan", "L. F. Drummy", "J. P. Simmons", "C. A. Bouman"],
         title="Rotationally-invariant non-local means for image denoising and tomography",
         venue="IEEE International Conference on Image Processing (ICIP)", year=2015, pages="542--546",
         abstract="https://engineering.purdue.edu/~bouman/publications/pdf/ICIP_2015_suhas.pdf",
         paper="https://engineering.purdue.edu/~bouman/publications/pdf/ICIP_2015_suhas.pdf",
         idea=("In non-local means, we remove noise from a small patch of an image by averaging it with similar patches. "
              "Normally, we miss a similar patch if it is rotated. We compare the patches in a way that does not depend on "
              "their rotation, and we use the result as a prior model in plug-and-play."),
         apps=("We used this to remove noise and to do tomography on samples with many copies of the same particle. We got "
              "sharper images with fewer artifacts.")),
    dict(key="sreehari2015advanced", kind="inproceedings",
         authors=["S. Sreehari", "S. V. Venkatakrishnan", "L. F. Drummy", "J. P. Simmons", "C. A. Bouman"],
         title="Advanced prior modeling for 3D bright field electron tomography",
         venue="Proc. SPIE 9401, Computational Imaging XIII", year=2015, pages="940108", doi="10.1117/12.2185603",
         abstract="https://engineering.purdue.edu/~bouman/publications/pdf/EI_2015.pdf",
         paper="https://engineering.purdue.edu/~bouman/publications/pdf/EI_2015.pdf",
         idea=("In many samples, we see the same structure again and again in three dimensions. We use this repetition when we "
              "reconstruct the sample from electron microscope images. To do so, we use 3D non-local means as the prior model "
              "in plug-and-play."),
         apps=("We reconstructed aluminum spheres and the protein ferritin in 3D, with lower error than we got with the usual "
              "prior model.")),
    dict(key="sreehari2012fast", kind="inproceedings",
         authors=["S. Sreehari", "H. Wu", "M. Ahmadi"],
         title="Fast modular reduction for large-integer multiplication for cryptosystem application",
         venue="Second International Conference on Digital Information and Communication Technology and its Applications (DICTAP)",
         year=2012, pages="226--229", doi="10.1109/DICTAP.2012.6215379",
         abstract="https://doi.org/10.1109/DICTAP.2012.6215379",
         idea=("We revise a known method for modular reduction, the Modified Barrett algorithm. We use special sets of numbers "
              "based on Mersenne and quasi-Mersenne primes."),
         apps=("We can use it in public-key cryptography. Compared with Modified Barrett, we improved the level of reduction "
              "by about 25% and the reduction time by more than 10%.")),
]

THESES = [
    dict(key="sreehari2017phd", kind="phdthesis", authors=["S. Sreehari"],
         title="Advanced prior modeling for nano-scale imaging", venue="PhD dissertation, Purdue University", school="Purdue University", year=2017,
         abstract="https://docs.lib.purdue.edu/dissertations/AAI10267889",
         idea=("Many materials and biological samples are made of the same small structure, repeated many times. In my "
              "dissertation, I use this repetition to get better images from fewer measurements. I show how we can use modern "
              "denoisers as prior models, with plug-and-play priors, for many kinds of imaging problems."),
         apps=("I used these methods for electron tomography, for super-resolution, and for filling in missing pixels in "
              "microscope images of materials and biological samples.")),
    dict(key="sreehari2012masc", kind="mastersthesis", authors=["S. Sreehari"],
         title="Fast modular reduction for large-integer multiplication", venue="MASc thesis, University of Windsor, Canada",
         school="University of Windsor", year=2012,
         abstract="https://scholar.uwindsor.ca/etd/5360",
         idea=("I propose four sets of numbers, based on Mersenne and quasi-Mersenne primes. With them, we can replace a "
              "single-precision multiplication with one addition and a few shifts. I also give a new algorithm for modular "
              "folding, a step in which we shorten a large number before we reduce it."),
         apps=("We can multiply large numbers faster in public-key cryptography.")),
]


def author_html(a):
    return f"<strong>{e(a)}</strong>" if a.endswith("Sreehari") else e(a)


def bibtex(p):
    names = " and ".join(p["authors"])
    f = [("author", names), ("title", "{" + p["title"] + "}")]
    if p["kind"] == "article":
        f.append(("journal", p["venue"]))
    elif p["kind"] == "inproceedings":
        f.append(("booktitle", p["venue"]))
    elif p["kind"] == "misc":
        f.append(("howpublished", p["venue"]))
    else:
        f.append(("school", p["school"]))
    for k in ("volume", "number", "pages"):
        if p.get(k):
            f.append((k, p[k]))
    f.append(("year", str(p["year"])))
    if p.get("doi"):
        f.append(("doi", p["doi"]))
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f)
    return f"@{p['kind']}{{{p['key']},\n{body}\n}}"


def entry(p):
    k = p["key"]
    cite = ", ".join(author_html(a) for a in p["authors"])
    venue = e(p["venue"])
    extra = []
    if p.get("volume"):
        extra.append(f"{p['volume']}" + (f"({p['number']})" if p.get("number") else ""))
    if p.get("pages"):
        extra.append(p["pages"].replace("--", "–"))
    venue_line = f"<em>{venue}</em>" + (", " + e(", ".join(extra)) if extra else "") + f", {p['year']}"
    out = [f'<article class="pub" id="{k}">',
           f'<p class="pub-title">{e(p["title"])}</p>',
           f'<p class="pub-authors">{cite}</p>',
           f'<p class="pub-venue">{venue_line}</p>']
    if p.get("awards"):
        out.append('<p class="pub-awards">' + "".join(f'<span class="award-badge">{e(a)}</span>' for a in p["awards"]) + "</p>")
    if p.get("note"):
        out.append(f'<p class="pub-note">{e(p["note"])}</p>')
    pills = []
    if p.get("abstract"):
        pills.append(f'<a class="pill" href="{e(p["abstract"])}">Abstract</a>')
    for name, field in (("Key idea", "idea"), ("Applications", "apps")):
        if p.get(field):
            pid = f"{k}-{field}"
            pills.append(f'<button class="pill" type="button" aria-expanded="false" aria-controls="{pid}">{name}</button>')
    pills.append(f'<button class="pill" type="button" aria-expanded="false" aria-controls="{k}-cite">Cite</button>')
    link = p.get("paper") or (f'https://doi.org/{p["doi"]}' if p.get("doi") else "")
    if link:
        pills.append(f'<a class="pill pill-main" href="{e(link)}">Full paper</a>')
    if p.get("poster"):
        pills.append(f'<a class="pill pill-main" href="{p["poster"]}">Poster (PDF)</a>')
    out.append('<div class="pills">' + "".join(pills) + "</div>")
    for name, field in (("Key idea", "idea"), ("Applications", "apps")):
        if p.get(field):
            out.append(f'<div class="pub-panel" id="{k}-{field}" hidden><p class="panel-label">{name}</p><p>{e(p[field])}</p></div>')
    out.append(f'<div class="pub-panel" id="{k}-cite" hidden><pre><code>{e(bibtex(p))}</code></pre>'
               f'<button class="pill copy-bib" type="button">Copy BibTeX</button></div>')
    out.append("</article>")
    return "\n".join(out)


def section(items):
    # raw: BibTeX uses double braces, which Jekyll's Liquid would otherwise try to read
    return '{% raw %}<div class="pub-list">\n' + "\n".join(entry(p) for p in items) + "\n</div>{% endraw %}"


BOOKS = [("Mathematical Fluency", "Expected 2027"), ("A Computational Imaging Anthology", "Expected 2027")]
PATENTS = [
    ("High frame-rate multichannel beam-scanning microscopy", "US Patent US10409047B2, 2019", ""),
    ("Bias-Mitigated Face ID Systems using Mix-and-Matched Generative Networks", "US Patent Pending, 2024; Provisional Patent 2023", ""),
    ("Network Based Features for Financial Crime Detection", "US Provisional Patent, 2019", "Wells Fargo Medallion for Most Innovative Patent (2020)"),
]
books = "<ul>" + "".join(f"<li><strong>Sreehari, S.</strong> ({y}). <em>{e(b)}</em>.</li>" for b, y in BOOKS) + "</ul>"
patents = "<ol>" + "".join(f"<li><strong>{e(n)}</strong> ({e(d)})" + (f"<br><strong>{e(a)}</strong>" if a else "") + "</li>" for n, d, a in PATENTS) + "</ol>"
out = pathlib.Path(__file__).parent / "_includes" / "publications.html"
out.write_text("\n".join(f"<h3 class=\"pub-group\">{t}</h3>\n{c}" for t, c in [
    ("Posters", section(POSTERS)), ("Journal articles", section(JOURNALS)), ("Conference papers", section(CONFS)), ("Books in preparation", books), ("Patents", patents), ("Theses", section(THESES))]) + "\n")
print("wrote", out, len(POSTERS) + len(JOURNALS) + len(CONFS) + len(THESES), "entries")
