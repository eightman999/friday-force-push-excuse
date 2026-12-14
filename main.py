import os

LINE = "I force-pushed main at 4:58pm Friday: the old history and I had irreconcilable differences, and I chose the version where the tests were still green."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
