from dataclasses import dataclass
from typing import Iterable, List, Tuple


@dataclass
class QueueScenario:
    """Captures a named queue and its service parameters."""
    name: str
    arrival_rate: float  # per unit time
    service_rate: float  # per unit time
    discipline: str = "fifo"


def simulate_queue(arrival_pattern: Iterable[float], service_time: float) -> Tuple[List[float], float]:
    """Do a simple backlog logging to mimic queue depth over time."""
    backlog = []
    occupied = 0.0
    for arrival in arrival_pattern:
        occupied = max(0.0, occupied - service_time)
        occupied += arrival
        backlog.append(occupied)
    return backlog, sum(backlog) / len(backlog) if backlog else 0.0
