---
layout: default
title: Resources
permalink: /resources/
kicker: "Resources"
heading: "Resources"
lead: "These are templates and materials from my lab, and you are welcome to use them. If you find a problem, please email me at ssreehari [at] utep [dot] edu."
---

I also recommend some talks on whales, conservation, and the risks of AI, and some books and courses. You will find them on the [CICI Lab resources page]({{ site.lab_url | relative_url }}resources.html).

## CICI Slides: a LaTeX slide theme

We use CICI Slides in my lab for research talks, lectures, and handouts. It is a LaTeX theme built on Beamer, so you can still use `\pause`, overlays, and frames from your old Beamer slides. I based the look on the slides I make for my own research talks. The whole theme is one file, `beamerthemecici.sty`. Put it in the same folder as your `.tex` file.

You can choose one of three looks:

| Look | Option | Use it for |
| --- | --- | --- |
| Standard | `look=standard` (default) | Research talks, lectures, group meetings |
| Plenary | `look=plenary` | Keynote-style talks with dark slides and large centered type |
| Handout | `look=handout` | Handouts with a cover page and three columns |

You can put the title at the top of the slide, or at the left with your main points under it. There are commands for explaining the parts of an equation, drawing boxes and arrows, stacking images, adding videos and quizzes, and printing citations at the bottom of a slide. The default color is pine green, and you can change it.

### Downloads

<ul class="download-list">
{% include download.html file="/assets/resources/cici-slides-v2.2.zip" label="CICI Slides, version 2.2 (.zip)" note="The theme file, a starter deck, and the three demo decks with their sources" %}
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

Compile at least twice, because the labels on equations, the arrows, and some images are only in the right place after the second run. Here is a short example:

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
  \takeaway{The one sentence you want people to remember.}
\end{frame}

\end{document}
```

Options go in the brackets of `\usetheme`, for example `\usetheme[look=plenary, accent=GreekBlue, logo=first]{cici}`. You will find every option and command in the manual. For a longer example, open `starter.tex` in the zip file.
