import requests
import folium
from folium.features import DivIcon 
from folium import Map, Marker, Icon, Popup, TileLayer, GeoJson, LayerControl


def route(start_lng , start_lat, end_lng, end_lat , profile="driving" , steps=True ,alternatives=False):
    base = "https://router.project-osrm.org/route/v1"
    coord = f"{start_lng},{start_lat};{end_lng},{end_lat}"
    params = {
        "overview":"full",
        "geometries":"geojson",
        "alternatives": "true" if alternatives else "false",
        "steps": "true" if steps else "false",
        "annotations": "true"
    }
    url = f"{base}/{profile}/{coord}"
    req  = requests.get(url , params=params, timeout=20)
    req.raise_for_status()
    data = req.json()
    if data.get("code") != "Ok" or not data.get("routes") :
        raise ValueError(f"{data.get('message', 'no route found')}")
    
    return data



r = route(31.2357, 30.0444, 31.1325, 29.9773)
# for route in r["routes"]:
#     print(route)

for i in range(len(r["routes"])):
    print(r["routes"][i]["legs"][i]["distance"])
    print("\n")



def to_arabic_instruction(typ, mod, name, duration=None, speed=None):
    if not name:
        name = "المسار الحالي"
    
    text = ""
    if typ == "depart":
        text = "انطلق"
    elif typ == "arrive":
        text = "وصلت إلى وجهتك"
    elif typ == "turn":
        if mod == "right":
            text = f"انعطف يمينًا إلى {name}"
        elif mod == "left":
            text = f"انعطف يسارًا إلى {name}"
        elif mod == "slight right":
            text = f"انعطف يمينًا قليلًا إلى {name}"
        elif mod == "slight left":
            text = f"انعطف يسارًا قليلًا إلى {name}"
        elif mod == "uturn":
            text = "استدر للخلف (U-turn)"
        else:
            text = f"انعطف نحو {name}"
    elif typ == "roundabout":
        text = f"ادخل الدوار ثم اخرج إلى {name}"
    elif typ == "merge":
        text = f"ادمج إلى {name}"
    elif typ == "continue":
        text = f"تابع السير إلى {name}"
    elif typ == "new name":
        text = f"استمر إلى {name}"
    else:
        text = f"تابع على {name}"
    
    if duration is not None:
        text += f" — المدة: {duration:.1f} ثانية"
    
    if speed is not None:
        text += f" — السرعة: {speed:.1f} م/ث"
    
    return text



r = route(31.2357, 30.0444, 31.1325, 29.9773)
for leg in r["routes"][0]["legs"] :
    for step in leg["steps"]:
        arabic_text = to_arabic_instruction(
            step["maneuver"]["type"],
            step["maneuver"].get("modifier", ""),  # ممكن modifier مش موجود
            step["name"]
        )
        print(arabic_text)


import folium
from folium import Map, Marker, Icon, Popup, TileLayer, GeoJson, LayerControl

start_lat, start_lng = 30.0444, 31.2357
end_lat, end_lng     = 29.9773, 31.1325

r = route(start_lng, start_lat, end_lng, end_lat)


m = Map(location=[start_lat, start_lng], zoom_start=13, tiles=None)


TileLayer(
    tiles="https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}",
    attr="&copy; Google",
    name="Google Hybrid",
    overlay=False,
    control=True
).add_to(m)



Marker([start_lat, start_lng], tooltip="نقطة البداية").add_to(m)
Marker([end_lat, end_lng], tooltip="نقطة النهاية").add_to(m)


GeoJson(r["routes"][0]["geometry"], name="Route").add_to(m)


for leg in r["routes"][0]["legs"]:
    for step in leg["steps"]:
        distance = step.get("distance")
        duration = step.get("duration")
        if distance is not None and duration:
            speed = distance / duration
        arabic_text = to_arabic_instruction(
            step["maneuver"]["type"],
            step["maneuver"].get("modifier", ""),
            step["name"],
            duration=step.get("duration"),
            speed=speed
        )
        coord = step.get("geometry", {}).get("coordinates", [])
        if coord:
            lat, lng = coord[0][1], coord[0][0]
            html_popup = f'<div style="min-width:150px; max-width:300px; font-size:14px; white-space:normal;">{arabic_text}</div>'
            popup = Popup(html_popup )
            Marker([lat, lng], popup=popup, icon=Icon(color="blue")).add_to(m)


m.save("route_map_.html")
