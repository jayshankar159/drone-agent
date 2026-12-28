import json
from detector import parse_frame, get_colour
from alerts import check_alert
from index import init_db, save_frame

def run_agent():
    con = init_db()
    con.execute("DELETE FROM frames")
    with open("data/simulated_frames.json") as f:
        frames = json.load(f)

    history, logs, alerts = [], [], []
    for fr in frames:
        objects = parse_frame(fr["description"])
        event = {**fr, "objects": objects, "colour": get_colour(fr["description"]), "alert": None}
        result = check_alert(event, history)
        if result:
            event["alert"] = f"{result[0]} - {result[1]}"
            alerts.append(event)
            logs.append(f"{result[1]}, {event['timestamp'][11:16]}. [{result[0]}]")
        elif "truck" in objects:
            logs.append(f"Blue Ford F150 spotted at {event['location']}, {event['timestamp'][11:16]}.")
        elif "suv" in objects:
            logs.append(f"White SUV spotted at {event['location']}, {event['timestamp'][11:16]}.")
        else:
            logs.append(f"{', '.join(objects)} spotted at {event['location']}, {event['timestamp'][11:16]}.")

        save_frame(con, event)
        history.append(event)
    return con, logs, alerts, history

if __name__ == "__main__":
    con, logs, alerts, history = run_agent()
    print("\n".join(logs))
    print("\nALERTS:", alerts)