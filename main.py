import os

LINE = "I force-pushed to main on Friday because the branch deserved a weekend too."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
