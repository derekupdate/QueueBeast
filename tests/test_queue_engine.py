from src.queue_engine import simulate_queue


def test_simulate_queue_returns_backlog():
    backlog, avg = simulate_queue([1, 0, 2], 0.5)
    assert len(backlog) == 3
    assert avg >= 0
