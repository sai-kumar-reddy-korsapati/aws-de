# DEA-C01 Study Hub build

The page is a single-page app, so Telugu is applied at run time: after each page renders, leaf blocks are hashed (`hk`) and swapped for `TE[hash]`; quiz questions are looked up in `TEQ` by the hash of the English question.

- `base_en.html` – the Weeks 1–2 page this build grew from (lessons, diagrams, first practice banks)
- `parts/` – everything added since: Weeks 3–8 and exam pages (`w*.js`; text after `//@@EXTRA` is practice and interview pages), toggle runtime and helpers (`infra.js`, `infra.css`), drill and mock pages, extra glossary rows, home-page edits
- `te/*.py` – Telugu: `T = {hash: html}` for blocks, `Q = {hash: {q, o, e, w}}` for questions (option arrays in the original English order)

```
python3 build.py           # writes ../../dea-c01/index.html and artifact.html
python3 build.py en-only   # en.html without Telugu, for extracting blocks
```
