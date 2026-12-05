from core.monitoring import collect_metrics


def test_monitoring_returns_required_metrics():

    metrics = collect_metrics()

    assert "cpu" in metrics
    assert "memory" in metrics
    assert "disk" in metrics
    assert "processes" in metrics
    assert "service_status" in metrics

    assert 0 <= metrics["cpu"] <= 100
    assert 0 <= metrics["memory"] <= 100
    assert 0 <= metrics["disk"] <= 100