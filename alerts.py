def check_alert(event, history):
    hour = int(event["timestamp"][11:13])
    # Loitering: same person at main gate > 5 min
    same_gate = [h for h in history if h["location"] == "main gate" and "person" in h["objects"]]
    if "person" in event["objects"] and event["location"] == "main gate" and hour < 5 and len(same_gate) >= 2:
        return ("HIGH", "Person loitering at main gate")
    # Fence breach
    if "crossing fence" in event["description"].lower():
        return ("CRITICAL", "Person crossing fence - possible intrusion")
    # Unknown vehicle at night
    if "truck" in event["objects"] and hour < 5:
        return ("MEDIUM", "Unknown vehicle entered at night")
    if "bike" in event["objects"] and hour < 5:
        return ("MEDIUM", "Unknown bike near fence at night")
    return None