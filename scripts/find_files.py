import os 
import subprocess

for root, _, files in os.walk("."):
    for file in files:
        file_path = os.path.join(root, file)
        if ".git" in file_path or "venv" in file_path:
            continue
        try:
            with open(file_path, "r") as r:
                file_length = len(r.read().split("\n"))
                if file_length < 19 and file_length > 0:
                    subprocess.run(f"git add {file_path}".split(" "))
        except:
            pass