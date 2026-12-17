"""Run the original three mapper/reducer pairs on generated, fictional rows."""
import csv
import io
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).parent
WEB, IOS, ANDROID = "Twitter Web App", "Twitter for iPhone", "Twitter for Android"


def row(text, likes=1, shares=0, client=WEB, state="New York",
        lat="40.75", lon="-73.99", hour=12):
    fields = [""] * 21
    fields[0] = f"2020-11-02 {hour:02}:00:00"
    fields[2:6] = [text, likes, shares, client]
    fields[13:15] = [lat, lon]
    fields[18] = state
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerow(fields)
    return buf.getvalue()


def sample():
    return "".join([
        row("Biden, Trump", 8, 3),
        row("Biden", 5, 1, IOS),
        row("BIDEN", 7, 2, ANDROID, lat="", lon=""),
        row("Trump", 4, 1, ANDROID, "California", "37.78", "-122.42"),
        row("Biden and Trump", 6, 2, IOS, "California", "34.05", "-118.24"),
        row("Trump", 12, 4, WEB, "Texas", "30.27", "-97.74"),
        row("Biden", 2, 1, WEB, hour=20),
        row("Weather", 50, 20, state="Florida"),
    ])


def stage(number, name, data):
    script = ROOT / f"s{number}" / f"{name}{number}.py"
    return subprocess.run([sys.executable, str(script)], input=data, universal_newlines=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout


def run(number, data):
    mapped = stage(number, "map", data)
    shuffled = sorted(mapped.splitlines(True), key=lambda line: line.split("\t")[0])
    return stage(number, "red", "".join(shuffled))


if __name__ == "__main__":
    if "--input" in sys.argv:
        print(sample(), end="")
    else:
        for i in [1, 2, 3]:
            print(f"\nJob {i}")
            print(run(i, sample()), end="")
