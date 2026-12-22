---
layout: default
title: Research
permalink: /research/
heading: "Research"
button_text: "Visit CICI Lab"
button_url: "/cicilab/research.html"
lead: "I work on computational imaging and machine learning. I am interested in what we can learn from data that are incomplete or noisy, when we also know something about how the data were measured. For my current research, please visit the CICI Lab."
---

## Research themes

### Plug-and-Play Priors (PnP)

To reconstruct an image from few measurements, we need to know something about what the image should look like. For many of the best denoisers, nobody has written this down as a probability model. With Plug-and-Play Priors, we use the denoiser itself. It is used in more than 100 research laboratories and in the fingerprint sensors of Samsung Galaxy phones.

### Consensus Equilibrium

Sometimes we have several models, and each of them is good at one part of a problem. With Consensus Equilibrium, we look for the answer on which they all agree, and we do not need to write down a single cost function. The National Science Foundation funded further work on this idea with a $1.2M grant.

### Latent space geometry for explainable AI

When a neural network has learned a poor representation of the data, I want to know where it went wrong. I use differential geometry, and in particular the Fisher-Rao metric, to find out.

### Privacy-preserving machine learning

We turn a face into a different image, such as a landscape, with generative networks. We can then check who a person is without showing their face.

<h2 id="publications">Publications</h2>

You will find journal articles, conference papers, books, patents and theses here. Citation counts are on [Google Scholar](https://scholar.google.com/citations?view_op=search_authors&mauthors=Suhas+Sreehari).

<!-- publications: start. This part is written by publications_build.py -->

### Journal articles

{% raw %}<div class="pub-list">
<article class="pub" id="buzzard2018plug">
<p class="pub-title">Plug-and-play unplugged: Optimization-free reconstruction using consensus equilibrium</p>
<p class="pub-authors">G. T. Buzzard, S. H. Chan, <strong>S. Sreehari</strong>, C. A. Bouman</p>
<p class="pub-venue"><em>SIAM Journal on Imaging Sciences</em>, 11(3), 2001–2020, 2018</p>
<p class="pub-note">The NSF funded further work on this idea with a $1.2M grant (Award #1763896).</p>
<div class="pills"><a class="pill" href="https://arxiv.org/abs/1705.08983">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="buzzard2018plug-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="buzzard2018plug-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="buzzard2018plug-cite">Cite</button><a class="pill pill-main" href="https://arxiv.org/pdf/1705.08983">Full paper</a></div>
<div class="pub-panel" id="buzzard2018plug-idea" hidden><p class="panel-label">Key idea</p><p>In plug-and-play methods, we usually look for the image that minimizes one cost function. In this paper, we do without that cost function. We take several models of the image, such as a fit to the data and a denoiser, and look for the image on which they all agree. We call it the consensus equilibrium, and we show how to compute it.</p></div>
<div class="pub-panel" id="buzzard2018plug-apps" hidden><p class="panel-label">Applications</p><p>We can use this to reconstruct images and to remove noise. In one example, we combined several neural network denoisers. We had not tuned any of them to the noise level, and together we got a better result from them than from any single one.</p></div>
<div class="pub-panel" id="buzzard2018plug-cite" hidden><pre><code>@article{buzzard2018plug,
  author = {G. T. Buzzard and S. H. Chan and S. Sreehari and C. A. Bouman},
  title = {{Plug-and-play unplugged: Optimization-free reconstruction using consensus equilibrium}},
  journal = {SIAM Journal on Imaging Sciences},
  volume = {11},
  number = {3},
  pages = {2001--2020},
  year = {2018}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2016plug">
<p class="pub-title">Plug-and-play priors for bright field electron tomography and sparse interpolation</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, S. V. Venkatakrishnan, B. Wohlberg, G. T. Buzzard, L. F. Drummy, J. P. Simmons, C. A. Bouman</p>
<p class="pub-venue"><em>IEEE Transactions on Computational Imaging</em>, 2(4), 408–423, 2016</p>
<p class="pub-awards"><span class="award-badge">2020 SIAM Imaging Sciences Best Paper Prize</span><span class="award-badge">2018 IEEE SPS Young Author Best Paper Award</span></p>
<div class="pills"><a class="pill" href="https://arxiv.org/abs/1512.07331">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2016plug-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2016plug-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2016plug-cite">Cite</button><a class="pill pill-main" href="https://arxiv.org/pdf/1512.07331">Full paper</a></div>
<div class="pub-panel" id="sreehari2016plug-idea" hidden><p class="panel-label">Key idea</p><p>To reconstruct an image from few measurements, we need a prior model, which is a description of what we expect the image to look like. For many of the best denoisers, nobody has written one down. With plug-and-play priors, we use the denoiser itself in place of the prior model. We work out when this converges, and we use the answer to design a new non-local means denoiser.</p></div>
<div class="pub-panel" id="sreehari2016plug-apps" hidden><p class="panel-label">Applications</p><p>We used it for bright field electron tomography and for filling in missing pixels in microscope images. When we need fewer measurements, we can scan faster and do less damage to the sample with the electron beam.</p></div>
<div class="pub-panel" id="sreehari2016plug-cite" hidden><pre><code>@article{sreehari2016plug,
  author = {S. Sreehari and S. V. Venkatakrishnan and B. Wohlberg and G. T. Buzzard and L. F. Drummy and J. P. Simmons and C. A. Bouman},
  title = {{Plug-and-play priors for bright field electron tomography and sparse interpolation}},
  journal = {IEEE Transactions on Computational Imaging},
  volume = {2},
  number = {4},
  pages = {408--423},
  year = {2016},
  doi = {10.1109/TCI.2016.2599778}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sullivan2014high">
<p class="pub-title">High frame-rate multichannel beam-scanning microscopy based on Lissajous trajectories</p>
<p class="pub-authors">S. Z. Sullivan, R. D. Muir, J. A. Newman, M. S. Carlsen, <strong>S. Sreehari</strong>, C. Doerge, N. J. Begue, R. M. Everly, C. A. Bouman, G. J. Simpson</p>
<p class="pub-venue"><em>Optics Express</em>, 22(20), 24224–24234, 2014</p>
<div class="pills"><a class="pill" href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4247188/">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sullivan2014high-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sullivan2014high-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sullivan2014high-cite">Cite</button><a class="pill pill-main" href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4247188/">Full paper</a></div>
<div class="pub-panel" id="sullivan2014high-idea" hidden><p class="panel-label">Key idea</p><p>We scan a laser across the sample with two fast mirrors, along a looping path called a Lissajous curve. If we use a short piece of the path, we get a quick, coarse image. If we use the whole path, we get a slower, sharper one. We get both from the same scan, and we estimate the pixels we missed with a model of the image.</p></div>
<div class="pub-panel" id="sullivan2014high-apps" hidden><p class="panel-label">Applications</p><p>We can record microscope video at up to about a thousand frames per second, on several detectors at once. We tested this with laser transmittance imaging and second harmonic generation microscopy.</p></div>
<div class="pub-panel" id="sullivan2014high-cite" hidden><pre><code>@article{sullivan2014high,
  author = {S. Z. Sullivan and R. D. Muir and J. A. Newman and M. S. Carlsen and S. Sreehari and C. Doerge and N. J. Begue and R. M. Everly and C. A. Bouman and G. J. Simpson},
  title = {{High frame-rate multichannel beam-scanning microscopy based on Lissajous trajectories}},
  journal = {Optics Express},
  volume = {22},
  number = {20},
  pages = {24224--24234},
  year = {2014},
  doi = {10.1364/OE.22.024224}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2012mersenne">
<p class="pub-title">Application of new classes of Mersenne primes for fast modular reduction for large-integer multiplication</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, H. Wu, M. Ahmadi</p>
<p class="pub-venue"><em>International Journal of Cyber-Security and Digital Forensics</em>, 1(1), 15–19, 2012</p>
<div class="pills"><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012mersenne-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012mersenne-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012mersenne-cite">Cite</button></div>
<div class="pub-panel" id="sreehari2012mersenne-idea" hidden><p class="panel-label">Key idea</p><p>In modular reduction, we divide by a large number and keep the remainder. Most of the work is in the multiplications. We choose numbers related to Mersenne primes, and we can then replace those multiplications with additions and a few bit shifts.</p></div>
<div class="pub-panel" id="sreehari2012mersenne-apps" hidden><p class="panel-label">Applications</p><p>In public-key cryptography, we multiply very large integers and reduce them again and again. With our choice of numbers, we can do this faster.</p></div>
<div class="pub-panel" id="sreehari2012mersenne-cite" hidden><pre><code>@article{sreehari2012mersenne,
  author = {S. Sreehari and H. Wu and M. Ahmadi},
  title = {{Application of new classes of Mersenne primes for fast modular reduction for large-integer multiplication}},
  journal = {International Journal of Cyber-Security and Digital Forensics},
  volume = {1},
  number = {1},
  pages = {15--19},
  year = {2012}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
</div>{% endraw %}

### Conference proceedings

{% raw %}<div class="pub-list">
<article class="pub" id="sreehari2025differential">
<p class="pub-title">Differential geometric view of information flow in neural nets</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, P. Ramuhalli, F. Liu</p>
<p class="pub-venue"><em>IS&amp;T Electronic Imaging: Computational Imaging</em>, 141-1–141-10, 2025</p>
<div class="pills"><a class="pill" href="https://library.imaging.org/ei/articles/37/14/COIMG-141">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2025differential-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2025differential-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2025differential-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.2352/EI.2025.37.14.COIMG-141">Full paper</a></div>
<div class="pub-panel" id="sreehari2025differential-idea" hidden><p class="panel-label">Key idea</p><p>We send a signal through a neural network and follow how its representation changes from layer to layer. We describe these changes with differential geometry, in the way one describes motion through space and time.</p></div>
<div class="pub-panel" id="sreehari2025differential-apps" hidden><p class="panel-label">Applications</p><p>When a network has learned a poor representation, we want to find out where it went wrong. We can use this view to look for the cause and to explain the network&#x27;s mistakes.</p></div>
<div class="pub-panel" id="sreehari2025differential-cite" hidden><pre><code>@inproceedings{sreehari2025differential,
  author = {S. Sreehari and P. Ramuhalli and F. Liu},
  title = {{Differential geometric view of information flow in neural nets}},
  booktitle = {IS&amp;T Electronic Imaging: Computational Imaging},
  pages = {141-1--141-10},
  year = {2025},
  doi = {10.2352/EI.2025.37.14.COIMG-141}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="lunga2025adversarial">
<p class="pub-title">Can adversarial modifications undermine super-resolution algorithms?</p>
<p class="pub-authors">L. Lunga, <strong>S. Sreehari</strong></p>
<p class="pub-venue"><em>IS&amp;T Electronic Imaging: Computational Imaging</em>, 2025</p>
<div class="pills"><a class="pill" href="https://library.imaging.org/ei/articles/37/14/COIMG-152">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="lunga2025adversarial-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="lunga2025adversarial-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="lunga2025adversarial-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.2352/EI.2025.37.14.COIMG-152">Full paper</a></div>
<div class="pub-panel" id="lunga2025adversarial-idea" hidden><p class="panel-label">Key idea</p><p>We try to fool super-resolution and classification models on purpose. We make misleading data points with generative adversarial networks and with SMOTE, a method for creating new examples between existing ones. Then we measure how much worse the models do.</p></div>
<div class="pub-panel" id="lunga2025adversarial-apps" hidden><p class="panel-label">Applications</p><p>We can test models for super-resolution, text and image classification, and face recognition in this way, and find their weak spots before we trust them.</p></div>
<div class="pub-panel" id="lunga2025adversarial-cite" hidden><pre><code>@inproceedings{lunga2025adversarial,
  author = {L. Lunga and S. Sreehari},
  title = {{Can adversarial modifications undermine super-resolution algorithms?}},
  booktitle = {IS&amp;T Electronic Imaging: Computational Imaging},
  year = {2025},
  doi = {10.2352/EI.2025.37.14.COIMG-152}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2023bias">
<p class="pub-title">Bias-mitigated face ID using secure generative transforms</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, H. Santos-Villalobos</p>
<p class="pub-venue"><em>Proc. SPIE 12675, Applications of Machine Learning 2023</em>, 126750K, 2023</p>
<div class="pills"><a class="pill" href="https://doi.org/10.1117/12.2677755">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2023bias-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2023bias-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2023bias-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.1117/12.2677755">Full paper</a></div>
<div class="pub-panel" id="sreehari2023bias-idea" hidden><p class="panel-label">Key idea</p><p>We turn each face into a picture of a natural landscape, using generative networks that we mix and match. In the landscape, we can no longer see the facial features that lead to bias, but we can still tell one person from another.</p></div>
<div class="pub-panel" id="sreehari2023bias-apps" hidden><p class="panel-label">Applications</p><p>We can check a person&#x27;s identity while keeping their face private and reducing bias.</p></div>
<div class="pub-panel" id="sreehari2023bias-cite" hidden><pre><code>@inproceedings{sreehari2023bias,
  author = {S. Sreehari and H. Santos-Villalobos},
  title = {{Bias-mitigated face ID using secure generative transforms}},
  booktitle = {Proc. SPIE 12675, Applications of Machine Learning 2023},
  pages = {126750K},
  year = {2023},
  doi = {10.1117/12.2677755}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="bhaduri2023measuring">
<p class="pub-title">Measuring transform invertibility with computational metrics</p>
<p class="pub-authors">A. Bhaduri, H. Santos-Villalobos, <strong>S. Sreehari</strong></p>
<p class="pub-venue"><em>Proc. SPIE 12675, Applications of Machine Learning 2023</em>, 126750F, 2023</p>
<div class="pills"><a class="pill" href="https://doi.org/10.1117/12.2677717">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="bhaduri2023measuring-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="bhaduri2023measuring-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="bhaduri2023measuring-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.1117/12.2677717">Full paper</a></div>
<div class="pub-panel" id="bhaduri2023measuring-idea" hidden><p class="panel-label">Key idea</p><p>To protect privacy, we can turn a face into another kind of image, such as a landscape. We then want to know how well we have hidden the face. We propose two metrics for this, and we use them to judge how hard it would be to get the face back.</p></div>
<div class="pub-panel" id="bhaduri2023measuring-apps" hidden><p class="panel-label">Applications</p><p>Before we use such a transform in a face ID system, we can check whether someone could undo it.</p></div>
<div class="pub-panel" id="bhaduri2023measuring-cite" hidden><pre><code>@inproceedings{bhaduri2023measuring,
  author = {A. Bhaduri and H. Santos-Villalobos and S. Sreehari},
  title = {{Measuring transform invertibility with computational metrics}},
  booktitle = {Proc. SPIE 12675, Applications of Machine Learning 2023},
  pages = {126750F},
  year = {2023},
  doi = {10.1117/12.2677717}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2020visualization">
<p class="pub-title">Visualization transforms of non-spatial data for convolutional neural networks</p>
<p class="pub-authors"><strong>S. Sreehari</strong></p>
<p class="pub-venue"><em>Proc. SPIE 11511, Applications of Machine Learning 2020</em>, 115110K, 2020</p>
<div class="pills"><a class="pill" href="https://doi.org/10.1117/12.2572485">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2020visualization-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2020visualization-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2020visualization-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.1117/12.2572485">Full paper</a></div>
<div class="pub-panel" id="sreehari2020visualization-idea" hidden><p class="panel-label">Key idea</p><p>Convolutional neural networks are made for images, but we keep much of our data in tables. I propose two ways to turn a row of a table into an image, so that we can train a convolutional network on it.</p></div>
<div class="pub-panel" id="sreehari2020visualization-apps" hidden><p class="panel-label">Applications</p><p>We can use this to make predictions from tables. On simulated and real data, I got better predictions this way than with random forests or with neural networks trained on the tables directly.</p></div>
<div class="pub-panel" id="sreehari2020visualization-cite" hidden><pre><code>@inproceedings{sreehari2020visualization,
  author = {S. Sreehari},
  title = {{Visualization transforms of non-spatial data for convolutional neural networks}},
  booktitle = {Proc. SPIE 11511, Applications of Machine Learning 2020},
  pages = {115110K},
  year = {2020},
  doi = {10.1117/12.2572485}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2017multi">
<p class="pub-title">Multi-resolution data fusion for super-resolution electron microscopy</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, S. V. Venkatakrishnan, K. L. Bouman, J. P. Simmons, L. F. Drummy, C. A. Bouman</p>
<p class="pub-venue"><em>IEEE Conference on Computer Vision and Pattern Recognition (CVPR) Workshops</em>, 88–96, 2017</p>
<div class="pills"><a class="pill" href="https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/html/Sreehari_Multi-Resolution_Data_Fusion_CVPR_2017_paper.html">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017multi-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017multi-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017multi-cite">Cite</button><a class="pill pill-main" href="https://arxiv.org/pdf/1612.00874">Full paper</a></div>
<div class="pub-panel" id="sreehari2017multi-idea" hidden><p class="panel-label">Key idea</p><p>We scan the whole sample at low resolution and a small part of it at high resolution. From the small part, we collect a library of image patches, and we learn from them how the material looks up close. We then use the library as the prior in plug-and-play to sharpen the rest of the scan. We need no other training data.</p></div>
<div class="pub-panel" id="sreehari2017multi-apps" hidden><p class="panel-label">Applications</p><p>We can image larger samples in the electron microscope, in less time and with fewer electrons. On real microscope data, we increased the resolution by factors of 4 to 16.</p></div>
<div class="pub-panel" id="sreehari2017multi-cite" hidden><pre><code>@inproceedings{sreehari2017multi,
  author = {S. Sreehari and S. V. Venkatakrishnan and K. L. Bouman and J. P. Simmons and L. F. Drummy and C. A. Bouman},
  title = {{Multi-resolution data fusion for super-resolution electron microscopy}},
  booktitle = {IEEE Conference on Computer Vision and Pattern Recognition (CVPR) Workshops},
  pages = {88--96},
  year = {2017},
  doi = {10.1109/CVPRW.2017.146}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="geiger2017sparse">
<p class="pub-title">Sparse sampling image reconstruction in Lissajous trajectory beam-scanning multiphoton microscopy</p>
<p class="pub-authors">A. C. Geiger, J. A. Newman, <strong>S. Sreehari</strong>, S. Z. Sullivan, C. A. Bouman, G. J. Simpson</p>
<p class="pub-venue"><em>Proc. SPIE 10076, High-Speed Biomedical Imaging and Spectroscopy II</em>, 1007606, 2017</p>
<p class="pub-awards"><span class="award-badge">SPIE Best Paper Award</span></p>
<div class="pills"><a class="pill" href="https://doi.org/10.1117/12.2253514">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="geiger2017sparse-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="geiger2017sparse-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="geiger2017sparse-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.1117/12.2253514">Full paper</a></div>
<div class="pub-panel" id="geiger2017sparse-idea" hidden><p class="panel-label">Key idea</p><p>We scan a laser along Lissajous curves and measure only some of the pixels. We also image several depths at once by separating them in time. Afterwards, we reconstruct the pixels we did not measure.</p></div>
<div class="pub-panel" id="geiger2017sparse-apps" hidden><p class="panel-label">Applications</p><p>We can image living cells quickly with multiphoton microscopy. We may be able to record the volume of a whole cell every millisecond.</p></div>
<div class="pub-panel" id="geiger2017sparse-cite" hidden><pre><code>@inproceedings{geiger2017sparse,
  author = {A. C. Geiger and J. A. Newman and S. Sreehari and S. Z. Sullivan and C. A. Bouman and G. J. Simpson},
  title = {{Sparse sampling image reconstruction in Lissajous trajectory beam-scanning multiphoton microscopy}},
  booktitle = {Proc. SPIE 10076, High-Speed Biomedical Imaging and Spectroscopy II},
  pages = {1007606},
  year = {2017},
  doi = {10.1117/12.2253514}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2015rotationally">
<p class="pub-title">Rotationally-invariant non-local means for image denoising and tomography</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, S. V. Venkatakrishnan, L. F. Drummy, J. P. Simmons, C. A. Bouman</p>
<p class="pub-venue"><em>IEEE International Conference on Image Processing (ICIP)</em>, 542–546, 2015</p>
<div class="pills"><a class="pill" href="https://engineering.purdue.edu/~bouman/publications/pdf/ICIP_2015_suhas.pdf">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015rotationally-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015rotationally-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015rotationally-cite">Cite</button><a class="pill pill-main" href="https://engineering.purdue.edu/~bouman/publications/pdf/ICIP_2015_suhas.pdf">Full paper</a></div>
<div class="pub-panel" id="sreehari2015rotationally-idea" hidden><p class="panel-label">Key idea</p><p>In non-local means, we remove noise from a small patch of an image by averaging it with similar patches. Normally, we miss a similar patch if it is rotated. We compare the patches in a way that does not depend on their rotation, and we use the result as a prior model in plug-and-play.</p></div>
<div class="pub-panel" id="sreehari2015rotationally-apps" hidden><p class="panel-label">Applications</p><p>We used this to remove noise and to do tomography on samples with many copies of the same particle. We got sharper images with fewer artifacts.</p></div>
<div class="pub-panel" id="sreehari2015rotationally-cite" hidden><pre><code>@inproceedings{sreehari2015rotationally,
  author = {S. Sreehari and S. V. Venkatakrishnan and L. F. Drummy and J. P. Simmons and C. A. Bouman},
  title = {{Rotationally-invariant non-local means for image denoising and tomography}},
  booktitle = {IEEE International Conference on Image Processing (ICIP)},
  pages = {542--546},
  year = {2015}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2015advanced">
<p class="pub-title">Advanced prior modeling for 3D bright field electron tomography</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, S. V. Venkatakrishnan, L. F. Drummy, J. P. Simmons, C. A. Bouman</p>
<p class="pub-venue"><em>Proc. SPIE 9401, Computational Imaging XIII</em>, 940108, 2015</p>
<div class="pills"><a class="pill" href="https://engineering.purdue.edu/~bouman/publications/pdf/EI_2015.pdf">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015advanced-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015advanced-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2015advanced-cite">Cite</button><a class="pill pill-main" href="https://engineering.purdue.edu/~bouman/publications/pdf/EI_2015.pdf">Full paper</a></div>
<div class="pub-panel" id="sreehari2015advanced-idea" hidden><p class="panel-label">Key idea</p><p>In many samples, we see the same structure again and again in three dimensions. We use this repetition when we reconstruct the sample from electron microscope images. To do so, we use 3D non-local means as the prior model in plug-and-play.</p></div>
<div class="pub-panel" id="sreehari2015advanced-apps" hidden><p class="panel-label">Applications</p><p>We reconstructed aluminum spheres and the protein ferritin in 3D, with lower error than we got with the usual prior model.</p></div>
<div class="pub-panel" id="sreehari2015advanced-cite" hidden><pre><code>@inproceedings{sreehari2015advanced,
  author = {S. Sreehari and S. V. Venkatakrishnan and L. F. Drummy and J. P. Simmons and C. A. Bouman},
  title = {{Advanced prior modeling for 3D bright field electron tomography}},
  booktitle = {Proc. SPIE 9401, Computational Imaging XIII},
  pages = {940108},
  year = {2015},
  doi = {10.1117/12.2185603}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2012fast">
<p class="pub-title">Fast modular reduction for large-integer multiplication for cryptosystem application</p>
<p class="pub-authors"><strong>S. Sreehari</strong>, H. Wu, M. Ahmadi</p>
<p class="pub-venue"><em>Second International Conference on Digital Information and Communication Technology and its Applications (DICTAP)</em>, 226–229, 2012</p>
<div class="pills"><a class="pill" href="https://doi.org/10.1109/DICTAP.2012.6215379">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012fast-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012fast-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012fast-cite">Cite</button><a class="pill pill-main" href="https://doi.org/10.1109/DICTAP.2012.6215379">Full paper</a></div>
<div class="pub-panel" id="sreehari2012fast-idea" hidden><p class="panel-label">Key idea</p><p>We revise a known method for modular reduction, the Modified Barrett algorithm. We use special sets of numbers based on Mersenne and quasi-Mersenne primes.</p></div>
<div class="pub-panel" id="sreehari2012fast-apps" hidden><p class="panel-label">Applications</p><p>We can use it in public-key cryptography. Compared with Modified Barrett, we improved the level of reduction by about 25% and the reduction time by more than 10%.</p></div>
<div class="pub-panel" id="sreehari2012fast-cite" hidden><pre><code>@inproceedings{sreehari2012fast,
  author = {S. Sreehari and H. Wu and M. Ahmadi},
  title = {{Fast modular reduction for large-integer multiplication for cryptosystem application}},
  booktitle = {Second International Conference on Digital Information and Communication Technology and its Applications (DICTAP)},
  pages = {226--229},
  year = {2012},
  doi = {10.1109/DICTAP.2012.6215379}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
</div>{% endraw %}

### Books in preparation

**Sreehari, S.** (Expected 2027). *Mathematical Fluency*.

**Sreehari, S.** (Expected 2027). *A Computational Imaging Anthology*.

### Patents

1. **High frame-rate multichannel beam-scanning microscopy** (US Patent US10409047B2, 2019)

2. **Bias-Mitigated Face ID Systems using Mix-and-Matched Generative Networks** (US Patent Pending, 2024; Provisional Patent 2023)

3. **Network Based Features for Financial Crime Detection** (US Provisional Patent, 2019)  
   **Wells Fargo Medallion for Most Innovative Patent (2020)**

### Theses

{% raw %}<div class="pub-list">
<article class="pub" id="sreehari2017phd">
<p class="pub-title">Advanced prior modeling for nano-scale imaging</p>
<p class="pub-authors"><strong>S. Sreehari</strong></p>
<p class="pub-venue"><em>PhD dissertation, Purdue University</em>, 2017</p>
<div class="pills"><a class="pill" href="https://docs.lib.purdue.edu/dissertations/AAI10267889">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017phd-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017phd-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2017phd-cite">Cite</button></div>
<div class="pub-panel" id="sreehari2017phd-idea" hidden><p class="panel-label">Key idea</p><p>Many materials and biological samples are made of the same small structure, repeated many times. In my dissertation, I use this repetition to get better images from fewer measurements. I show how we can use modern denoisers as prior models, with plug-and-play priors, for many kinds of imaging problems.</p></div>
<div class="pub-panel" id="sreehari2017phd-apps" hidden><p class="panel-label">Applications</p><p>I used these methods for electron tomography, for super-resolution, and for filling in missing pixels in microscope images of materials and biological samples.</p></div>
<div class="pub-panel" id="sreehari2017phd-cite" hidden><pre><code>@phdthesis{sreehari2017phd,
  author = {S. Sreehari},
  title = {{Advanced prior modeling for nano-scale imaging}},
  school = {Purdue University},
  year = {2017}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
<article class="pub" id="sreehari2012masc">
<p class="pub-title">Fast modular reduction for large-integer multiplication</p>
<p class="pub-authors"><strong>S. Sreehari</strong></p>
<p class="pub-venue"><em>MASc thesis, University of Windsor, Canada</em>, 2012</p>
<div class="pills"><a class="pill" href="https://scholar.uwindsor.ca/etd/5360">Abstract</a><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012masc-idea">Key idea</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012masc-apps">Applications</button><button class="pill" type="button" aria-expanded="false" aria-controls="sreehari2012masc-cite">Cite</button></div>
<div class="pub-panel" id="sreehari2012masc-idea" hidden><p class="panel-label">Key idea</p><p>I propose four sets of numbers, based on Mersenne and quasi-Mersenne primes. With them, we can replace a single-precision multiplication with one addition and a few shifts. I also give a new algorithm for modular folding, a step in which we shorten a large number before we reduce it.</p></div>
<div class="pub-panel" id="sreehari2012masc-apps" hidden><p class="panel-label">Applications</p><p>We can multiply large numbers faster in public-key cryptography.</p></div>
<div class="pub-panel" id="sreehari2012masc-cite" hidden><pre><code>@mastersthesis{sreehari2012masc,
  author = {S. Sreehari},
  title = {{Fast modular reduction for large-integer multiplication}},
  school = {University of Windsor},
  year = {2012}
}</code></pre><button class="pill copy-bib" type="button">Copy BibTeX</button></div>
</article>
</div>{% endraw %}

<!-- publications: end -->
