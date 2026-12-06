import sys, json, importlib.util, glob, os
# compile src/<prefix>*.py dicts into te_<target>/<name>.json
for f in sorted(glob.glob("src/*.py")):
    spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    name = os.path.basename(f)[:-3]
    target = "te_book" if name.startswith("b") else "te_course"
    json.dump(m.T, open(f"{target}/{name}.json", "w"), ensure_ascii=False)
    print(name, len(m.T))
