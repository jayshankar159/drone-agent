def parse_frame(description: str):
    d = description.lower()
    objects = []
    if "f150" in d or "truck" in d:
        objects.append("truck")
    if "suv" in d:
        objects.append("suv")
    if "bike" in d:
        objects.append("bike")
    if "person" in d:
        objects.append("person")
    if "blue" in d:
        objects.append("blue_truck")
    return objects

def get_colour(description: str):
    for c in ["blue", "white", "black", "red"]:
        if c in description.lower():
            return c
    return "unknown"