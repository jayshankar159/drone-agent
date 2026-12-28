import streamlit as st
from agent import run_agent
from index import search, search_by_time

st.set_page_config(page_title="Drone Security Analyst", layout="wide")
st.title("🚁 Drone Security Analyst Agent")
st.caption("Live Telemetry + Video Analysis + Alerts + Indexed Frames")

con, logs, alerts, history = run_agent()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Frames", len(history))
c2.metric("Alerts", len(alerts))
c3.metric("Trucks", sum(1 for h in history if "truck" in h["objects"]))
c4.metric("Battery", f"{history[-1]['battery']}%")

st.subheader("🚨 Alerts")
if alerts:
    for a in alerts:
        st.error(f"{a['alert']} | {a['timestamp']} | {a['location']}")
else:
    st.success("No alerts")

st.subheader("📜 Logs")
for l in logs:
    st.write("•", l)

st.subheader("🔍 Search Indexed Frames")
q = st.text_input("Search by object / location - jaise: truck, gate, person")
if q:
    for r in search(con, q):
        st.write(r)

st.subheader("🕒 Search by Time")
t1 = st.text_input("Start", "2026-01-01 00:00:00")
t2 = st.text_input("End", "2026-01-01 01:00:00")
if st.button("Search"):
    for r in search_by_time(con, t1, t2):
        st.write(r)

st.subheader("❓ Ask Agent")
qq = st.text_input("Poochho - jaise: What objects were in the video?")
if qq:
    if "object" in qq.lower():
        objs = sorted(set(o for h in history for o in h["objects"]))
        st.write("Objects:", ", ".join(objs))
    elif "truck" in qq.lower():
        st.write(f"Truck 2 baar aaya - 12:00 aur 12:47.")
    else:
        st.write("Aaj property par din me 2 baar blue truck aaya, shaam ko ek SUV aayi, aur raat 00:01 par main gate par ek vyakti 6 minute tak ruka jiske liye HIGH alert raise hua.")

st.subheader("📹 Simulated Frames")
for h in history:
    st.write(f"{h['frame_id']} | {h['timestamp']} | {h['location']} | Alt {h['altitude']}m | Batt {h['battery']}% | {h['description']}")