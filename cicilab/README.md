# CICI Lab website

The website of the CICI Lab (Computational Intelligence for Collective Impact), Department of Electrical and Computer Engineering, The University of Texas at El Paso.

It is a plain static site: eight HTML pages, one stylesheet and one small script. GitHub Pages serves it as is, with no build step on GitHub.

## Pages

| File | Page |
| --- | --- |
| `index.html` | About |
| `research.html` | Current research, past research and publications. The same page is written for the personal site |
| `members.html` | Director, students, collaborators, past mentees |
| `teaching.html` | Courses, each linking to the course page on ssreehari.github.io |
| `cici-slides.html`, `cici-slides-app.html` | One page for each piece of software. They open from the blocks on Resources |
| `software.html`, `shuttle-launch-lab.html`, `python-practice-notebook.html` | Send old links to Resources and to the course page |
| `resources.html` | Software, learning and inspiration. The same page is written for the personal site |
| `contact.html` | Contact details, collaboration topics |
| `apply.html` | How to apply |

## Putting it online

1. Create a new GitHub repository. Two common choices:
   - `cici-lab.github.io` under a GitHub organization named `cici-lab`, which serves the site at https://cici-lab.github.io
   - `cicilab` under your own account, which serves it at https://ssreehari.github.io/cicilab/
2. Upload every file in this folder, keeping the `assets` folder as it is. Include the empty `.nojekyll` file.
3. In the repository, open Settings, then Pages. Under "Build and deployment", choose "Deploy from a branch", pick `main` and `/ (root)`, and save.
4. The site appears at the address above within a minute or two.

## Editing content

All page text lives in `build.py`, in plain Python lists near the top of each page's section (projects, publications, members, courses, resources, collaboration topics). After editing, run

```
python3 build.py
```

and commit the regenerated HTML files. The header, footer, navigation and print box are written once in `build.py` and repeated on every page.

The Math for AI links point to https://ssreehari.github.io/teaching/math-for-ai/, the course page on the personal site. To change a course URL, edit the `current` list and the `news` list in `build.py`.

## Printing

Pressing Ctrl+P or Cmd+P, or the "Print this page" button, opens a box asking whether the visitor really wants to print. If they continue, the page switches to a white version with a Print button. Printing from the browser menu skips the box, but the printout is still on white, through the print stylesheet in `assets/style.css`.

## Colors and fonts

Charcoal `#26282B` and `#1C1D20`, off-white `#F2F1EE`, light Greek blue `#D7E6F7` (main color on charcoal) and Greek blue `#0D5EAF` (accent on charcoal, main color on white). Headings use Montserrat and body text uses Inter, both from Google Fonts. Logo files are in `assets/`.
