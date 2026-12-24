# Wenjie Luo's portfolio

Static bilingual portfolio deployed through GitHub Pages. Open `index.html`
locally, or serve this directory with `python -m http.server 8000`.

- Chinese page: `index.html`
- English page: `en.html`
- Bilingual engineering case hub: `cases/index.html` and `cases/en.html`
- Projects by field: `resumes/index.html` (seven fields, two projects each)
- Project runtime guide: [RUNNABLE_PROJECTS.md](https://github.com/LUOaini1213/LUOaini1213/blob/master/RUNNABLE_PROJECTS.md)

The project section opens with three selected cases: fp16x3 GPU computing,
Civil Buddy's engineering workflow and Glass Box observability. The remaining
projects, including Keeta customer-feedback analysis and the LLM judge
experiments, have expandable index entries. The bilingual Keeta entry links
its aggregate dashboard, analysis report and reproducible repository,
and states the AI-assisted reference and self-selected-review limitations.
Existing `#proj-*` links open the corresponding entry, including on a direct
visit or browser back/forward navigation. Both languages retain the same cases.
Language switches keep the current project fragment and open its matching entry.
Direct links and history navigation jump immediately to the case, clearing the
fixed navigation without a long page-scroll animation.
`resumes/index.html` links each of seven fields to two relevant projects or experience
entries. The site offers no CV files; a current CV is sent by e-mail on request.

The October engineering cases connect manufacturing replanning, IFC review and
driving-scene 3DGS to their demonstrations, implementation choices and limits.
The manufacturing public page is a recorded replay; its local demo invokes the
actual solver. The IFC demonstration uses an authored small model and illustrative
rules. The 3DGS page loads the actual scene and retains its data attribution.
The IFC demonstration contains no rows of the official rulebook.

`scripts/build_cases.py` is the source of the eight static bilingual case pages.
Run it after editing their content, then validate with:

```bash
python scripts/build_cases.py --check
python scripts/check_site.py
```

The check requires Node for JavaScript syntax validation, verifies local links and
case language pairs, protects the existing project anchors and fails if a PDF
is back in the root or directly in `resumes/`. GitHub Pages continues publishing from `main /`; the checks do not
perform deployment or claim browser acceptance.

The project cards quote each repository's default branch; the CE5001 card, which has no
repository, quotes its report. All cards were compared with these sources on 24 December 2026.

