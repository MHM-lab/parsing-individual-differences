# Parsing Individual Differences in Brain Disorders

Course homepage of the Laboratory for Mental Health Mapping (MHM Lab), Friedrich Schiller University Jena.
Live at **https://mhm-lab.github.io/parsing-individual-differences/** and linked from the lab's
[Teaching page](https://mhm-lab.github.io/teaching/).

Built from the MHM Lab course template. To update: edit `course.py`, run `python3 build.py`, commit and push.
Slides, notebooks and lecture notes are **not** published here.

The template is shared with [Landmark Ideas](https://github.com/MHM-lab/50-influential-ideas): both course pages use the
same `build.py` and `template.html`, so they look and read alike (key facts, about, structure, format, assessment,
schedule, sessions with readings always visible, optional readings folded, a button back to the Teaching page).
When you change the template, copy `build.py` and `template.html` to the other course too.

Settings shared by both courses: `FACTS` (four key facts under the title), `SESSION_WORD` (Session or Lecture),
`TEACHING_ID`, `THREADS` (ideas that run through several sessions), an optional one-line note per reading, and an
`EXTRA` section with a list and/or a two-column table.

Additions used by this course (all optional settings in `course.py`):
`HERO_FIGURE` (small growth chart beside the title), `FORMAT_TITLE`, `TAG_LABEL` with `TAGS` used for
speakers, `SPEAKERS` (photos in `photos/`, shown in a Speakers section and in each session),
`WORKSHOPS` (Hands-on section), an optional `about` line per session, *italic* text, and
Open all / Close all buttons.

---

# MHM Lab course page template

A starting point for a course homepage in the lab's style, like
[Landmark Ideas in Neuroscience, Psychology & Machine Learning](https://mhm-lab.github.io/50-influential-ideas/).
Each course gets its own repository on the MHM-lab GitHub, its own page at `https://mhm-lab.github.io/<slug>/`,
and a short entry with a **Course homepage** button on the [Teaching page](https://mhm-lab.github.io/teaching/).

This is about the **setup**, not the teaching format: your course keeps its own structure, sessions and assessment.

## What is in here

| File | What it is |
|---|---|
| `course.py` | **The only file you edit.** Title, description, session format, assessment, parts, sessions and readings. |
| `build.py` | Turns `course.py` into `index.html` and `references.bib`. Python 3.8+, no packages needed. |
| `template.html` | The page layout in the lab style. Change only if you need a new section. |
| `logo.png` | Lab logo, embedded in the page. |
| `teaching_entry.yml` | The entry to add to the lab website's Teaching page. |
| `.gitignore` | Keeps slides, PDFs and private notes out of the repository. |

## Steps

1. **Choose a short slug**, lower case with hyphens, for example `parsing-individual-differences`.
   It is used for the repository name, the web address and the Teaching-page entry.
2. **Edit `course.py`** and run `python3 build.py`. Open `index.html` in a browser to check it.
3. **Create the repository** `MHM-lab/<slug>` on GitHub (public), then push:
   ```
   git init -b main
   git add -A
   git commit -m "Course homepage"
   git remote add origin https://github.com/MHM-lab/<slug>.git
   git push -u origin main
   ```
4. **Turn on GitHub Pages**: repository Settings → Pages → Deploy from a branch → `main` / root.
   After a minute the page is live at `https://mhm-lab.github.io/<slug>/`.
5. **Add the course to the Teaching page**: copy `teaching_entry.yml` into `_data/courses.yml` of the
   `mhm-lab.github.io` repository, fill it in, and send it to Thomas (or open a pull request).

To update the page later, edit `course.py`, run `python3 build.py`, then commit and push.

## Rules

- **Slides stay private.** GitHub Pages sites are public, so slides, quiz answers and lecture notes never go
  into a course repository. Keep them in the lab's private storage. The `.gitignore` blocks common slide
  and document formats as a safety net; do not override it.
- **Do not give away lecture content.** The page is for organisation: overview, format, assessment,
  schedule and readings.
- **Use your own GitHub account** when you commit, so changes are attributed to you
  (`git config user.name` and `git config user.email` should match your GitHub account).
- Coordinate topics and readings with the other lab courses so they complement each other.
