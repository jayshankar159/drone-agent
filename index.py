import sqlite3

def init_db():
    con = sqlite3.connect(":memory:", check_same_thread=False)
    con.execute("""CREATE TABLE IF NOT EXISTS frames
        (frame_id TEXT, timestamp TEXT, location TEXT, objects TEXT, description TEXT, alert TEXT)""")
    return con

def save_frame(con, event):
    con.execute("INSERT INTO frames VALUES (?,?,?,?,?,?)",
        (event["frame_id"], event["timestamp"], event["location"],
         ",".join(event["objects"]), event["description"], event["alert"] or ""))
    con.commit()

def search(con, query=""):
    q = f"%{query.lower()}%"
    return con.execute("SELECT * FROM frames WHERE lower(objects) LIKE ? OR lower(location) LIKE ? OR lower(description) LIKE ?",
        (q, q, q)).fetchall()

def search_by_time(con, start, end):
    return con.execute("SELECT * FROM frames WHERE timestamp BETWEEN ? AND ?", (start, end)).fetchall()
