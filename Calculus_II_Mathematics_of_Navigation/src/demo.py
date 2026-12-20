"""Run the sample Mathematics of Navigation scenario."""
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from navigation import simulate_route  # noqa: E402


def main():
    result = simulate_route()
    print("MATHEMATICS OF NAVIGATION — SAMPLE ROUTE")
    print(f"Duration:                 {result['time'][-1]:.2f} hours")
    print(f"Distance travelled:       {result['distance_nm']:.3f} NM")
    print(f"East displacement:        {result['east_displacement_nm']:.3f} NM")
    print(f"North displacement:       {result['north_displacement_nm']:.3f} NM")
    print(f"Straight-line displacement: {result['displacement_nm']:.3f} NM")
    print(f"Average speed:            {result['average_speed_knots']:.3f} knots")

    plt.figure(figsize=(8, 6))
    plt.plot(result["x"], result["y"], label="Vessel path")
    plt.scatter([result["x"][0]], [result["y"][0]], label="Start")
    plt.scatter([result["x"][-1]], [result["y"][-1]], label="Finish")
    plt.xlabel("East displacement (NM)")
    plt.ylabel("North displacement (NM)")
    plt.title("Illustrative vessel route")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
