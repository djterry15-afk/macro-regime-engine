import subprocess

scripts = [
    "src/ingest.py",
    "src/clean.py",
    "src/score.py",
    "src/report.py"
]

for script in scripts:
    print(f"\nRunning {script}...")
    subprocess.run(["python", script], check=True)

print("\nMacro pipeline complete.")