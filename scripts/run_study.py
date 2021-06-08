from pathlib import Path
import json

from src.queue_engine import QueueScenario, simulate_queue
from src.idea_forge import idea_bundle

SCENARIO_FILE = Path(__file__).resolve().parents[1] / "data" / "queue_definitions.json"


def load_scenarios():
    with open(SCENARIO_FILE, "r") as handle:
        raw = json.load(handle)
    return [QueueScenario(**entry) for entry in raw]


def run():
    print("Study run for StochasticQueueSmith")
    scenarios = load_scenarios()
    for scenario in scenarios:
        arrivals = [scenario.arrival_rate for _ in range(5)]
        backlog, avg = simulate_queue(arrivals, scenario.service_rate)
        print(f"{scenario.name}: avg backlog {avg:.2f} over {len(backlog)} ticks")

    idea = idea_bundle(seed=42)
    print("Idea bundle:", idea)


if __name__ == "__main__":
    run()
