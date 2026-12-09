import json, importlib.util, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in sorted(glob.glob("src/*.py")):
    spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    json.dump(m.T, open(f"te/{os.path.basename(f)[:-3]}.json", "w"), ensure_ascii=False)
