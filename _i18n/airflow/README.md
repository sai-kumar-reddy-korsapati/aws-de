# Airflow guide: sources

Run `python3 build.py` here to rebuild `../../airflow-de/index.html`.

- `lessons.html`: the full lessons. `home.html`: the start page.
- `easy.py`: the easy version of each lesson (idea, story, Telugu, question, animated scene). `python3 easy.py` checks it.
- `problems.py`: coding problems with starter, hints, solution and checks.
- `shim.py`: the practice simulator that runs in the browser with Pyodide. It is not Airflow; it copies the parts the exercises use.
- `pre.js` (tabs, scenes, labs, editor), `main.js` (navigation, highlighting, quiz), `app.css`.

After changing a problem, run its solution in the simulator and load it in the Airflow version that MWAA runs.
