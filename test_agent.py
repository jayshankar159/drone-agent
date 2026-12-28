from agent import run_agent
def test_truck_logged():
    _, logs, _, _ = run_agent()
    assert any("F150" in l for l in logs)
def test_midnight_alert():
    _, _, alerts, _ = run_agent()
    assert any("loitering" in a["alert"].lower() for a in alerts)
def test_no_daytime_false_alert():
    _, _, alerts, _ = run_agent()
    assert not any("14:00" in a["timestamp"] for a in alerts)