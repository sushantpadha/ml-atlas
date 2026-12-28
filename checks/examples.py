import json
import runpy
import sys

for example in json.load(sys.stdin):
    path = example["script"]
    runpy.run_path(path, run_name="__main__")
    for index, sample in enumerate(example["samples"]):
        name = f"{path} sample {index + 1}"
        exec(compile(sample, name, "exec"), {"__name__": "__main__"})
