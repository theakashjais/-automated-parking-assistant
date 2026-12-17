"""Generate an offline replay and a machine-readable validation summary."""
import json
import csv
from pathlib import Path
from parking import SCENES, simulate

data = {name: simulate(name) for name in SCENES}
template = Path("viewer.html").read_text()
Path("demo.html").write_text(template.replace("/*DATA*/{}", json.dumps(data)))
with open("results.csv", "w", newline="") as out:
    table = csv.writer(out)
    table.writerow(["scenario", "result", "travel_m", "rear_x_m", "rear_y_m", "yaw_deg"])
    for name, run in data.items():
        end = run["frames"][-1]
        table.writerow([name, end["state"], *[round(end[k], 3) for k in ("distance", "x", "y", "yaw")]])
