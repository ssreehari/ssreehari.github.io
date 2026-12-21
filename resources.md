---
layout: default
title: Resources
permalink: /resources/
kicker: "Resources"
heading: "Resources"
lead: "Templates and materials from my lab that others are welcome to use. If you use one and find a problem, email me at ssreehari [at] utep [dot] edu."
---

Talks I recommend, on whales, conservation, and the risks of AI, and learning resources sorted by topic are on the [CICI Lab resources page]({{ site.lab_url | relative_url }}resources.html).

## CICI Slides: a LaTeX slide theme

CICI Slides is the LaTeX slide theme my lab uses for research talks, lectures, and handouts. It runs on the Beamer class, so `\pause`, overlays, and frames from existing Beamer decks keep working, while the slides take a clean, plain look modeled on my own research-talk decks. The whole theme is one file, `beamerthemecici.sty`, which sits next to your `.tex` file.

The theme has three looks, chosen with one option:

| Look | Option | Use it for |
| --- | --- | --- |
| Standard | `look=standard` (default) | Research talks, lectures, group meetings |
| Plenary | `look=plenary` | Keynote-style talks: dark slides, large centered type, one idea per slide |
| Handout | `look=handout` | Pages people read later: a cover, then dense three-column notes |

Along with the usual Beamer pieces, it adds two slide layouts (title on top, or title at the left with highlights under it), tags, a question bar that leads into the next slide, takeaway bars, image stacks, boxes and arrows, explained equations, citations printed at the bottom of each slide, a spotlight, quizzes, video and GIFs, and a named color palette with a pine green accent.

### Downloads

<ul class="download-list">
{% include download.html file="/assets/resources/cici-theme-v2.2.zip" label="CICI Slides theme, v2.2 (.zip)" note="The theme file, a starter deck, and the three demo decks with their sources" %}
{% include download.html file="/assets/resources/cici-slides-manual.pdf" label="User manual (PDF)" note="Install, options, every command, and troubleshooting" %}
{% include download.html file="/assets/resources/demo.pdf" label="Sample deck: standard look (PDF)" %}
{% include download.html file="/assets/resources/demo-plenary.pdf" label="Sample deck: plenary look (PDF)" %}
{% include download.html file="/assets/resources/demo-handout.pdf" label="Sample handout (PDF)" %}
</ul>

### Getting started

You need a full TeX distribution (TeX Live, MacTeX, or MiKTeX). Unzip the theme, put `beamerthemecici.sty` in the folder with your deck, and compile with LuaLaTeX or XeLaTeX:

```
latexmk -lualatex talk.tex
```

Compile at least twice, because equation labels, pinned images, and arrows take their positions from the second run. A minimal deck looks like this:

```latex
\documentclass[aspectratio=169,9pt]{beamer}
\usetheme{cici}

\title{Title of the talk}
\author{Your name}
\institute{Your institution}

\begin{document}

\begin{frame}[plain]
  \titlepage
\end{frame}

\section{First part}

\begin{frame}{Slide title}{Optional subtitle}
  \begin{itemize}
    \item First point
    \item Second point, with \important{the key term} marked
  \end{itemize}
  \takeaway{The one sentence this slide should leave behind.}
\end{frame}

\end{document}
```

Options go in the brackets of `\usetheme`, for example `\usetheme[look=plenary, accent=GreekBlue, logo=first]{cici}`. The manual lists every option and command, and `starter.tex` in the zip is a fuller first deck to copy from.
